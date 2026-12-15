# coding: utf-8
"""
 Licensed to the Apache Software Foundation (ASF) under one
 or more contributor license agreements.  See the NOTICE file
 distributed with this work for additional information
 regarding copyright ownership.  The ASF licenses this file
 to you under the Apache LICENSE, Version 2.0 (the
 "LICENSE"); you may not use this file except in compliance
 with the LICENSE.  You may obtain a copy of the LICENSE at

     http://www.apache.org/licenses/LICENSE-2.0

 Unless required by applicable law or agreed to in writing,
 software distributed under the LICENSE is distributed on an
 "AS IS" BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY
 KIND, either express or implied.  See the LICENSE for the
 specific language governing permissions and limitations
 under the LICENSE.
"""

from unittest.mock import Mock

import pytest
from requests import Request, Response

from huaweicloudsdkcore.auth.credentials import BasicCredentials
from huaweicloudsdkcore.client import Client, ClientBuilder
from huaweicloudsdkcore.http.http_config import HttpConfig
from huaweicloudsdkcore.sdk_request import SdkRequest


@pytest.mark.parametrize("asynchronous", [False, True], ids=["sync", "async"])
@pytest.mark.parametrize(
    "ca_cert,ignore_ssl_verification,expected_verify",
    [
        (None, False, True),
        (None, True, False),
        ("ca.pem", False, "ca.pem"),
        ("ca.pem", True, False),
    ],
    ids=["default-verification", "skip-verification", "ca-bundle", "skip-with-ca-bundle"],
)
def test_http_client_respects_ssl_verification_config(
        monkeypatch, asynchronous, ca_cert, ignore_ssl_verification, expected_verify):
    config = HttpConfig.get_default_config()
    config.ssl_ca_cert = ca_cert
    config.ignore_ssl_verification = ignore_ssl_verification
    client = ClientBuilder(Client) \
        .with_http_config(config) \
        .with_credentials(BasicCredentials("AccessKey", "SecretKey", "ProjectId")) \
        .with_endpoint("https://example.invalid") \
        .build()
    http_client = client.get_http_client()
    request = SdkRequest(schema="https", host="example.invalid", uri="/", header_params={})
    response = Response()
    response.status_code = 200
    response._content = b"{}"
    response.request = Request("GET", request.url).prepare()
    invoke = Mock(return_value=response)
    monkeypatch.setattr(http_client._session, "request", invoke)

    try:
        if asynchronous:
            actual_response = http_client.do_request_async(request, []).result(timeout=5)
        else:
            actual_response = http_client.do_request_sync(request)

        assert actual_response is response
        invoke.assert_called_once()
        verify = invoke.call_args[1]["verify"]
        if isinstance(expected_verify, bool):
            assert verify is expected_verify
        else:
            assert verify == expected_verify
    finally:
        client.close()
        http_client.executor.shutdown(wait=True)
