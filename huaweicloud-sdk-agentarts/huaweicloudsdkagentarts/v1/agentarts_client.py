# coding: utf-8

from __future__ import absolute_import

import importlib
import warnings

from huaweicloudsdkcore.client import Client, ClientBuilder
from huaweicloudsdkcore.utils import http_utils
from huaweicloudsdkcore.sdk_stream_request import SdkStreamRequest

try:
    from huaweicloudsdkcore.invoker.invoker import SyncInvoker
except ImportError as e:
    warnings.warn(str(e) + ", please check if you are using the same versions of 'huaweicloudsdkcore' and 'huaweicloudsdkagentarts'")


class AgentArtsClient(Client):
    def __init__(self):
        super().__init__()
        self.model_package = importlib.import_module("huaweicloudsdkagentarts.v1.model")

    @classmethod
    def new_builder(cls, clazz=None):
        if not clazz:
            client_builder = ClientBuilder(cls)
        else:
            if clazz.__name__ != "AgentArtsClient":
                raise TypeError("client type error, support client type is AgentArtsClient")
            client_builder = ClientBuilder(clazz)

        

        return client_builder

    def batch_create_core_browser_profile_tags(self, request):
        r"""批量添加浏览器配置标签

        该API用于批量添加浏览器配置标签。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for BatchCreateCoreBrowserProfileTags
        :type request: :class:`huaweicloudsdkagentarts.v1.BatchCreateCoreBrowserProfileTagsRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.BatchCreateCoreBrowserProfileTagsResponse`
        """
        http_info = self._batch_create_core_browser_profile_tags_http_info(request)
        return self._call_api(**http_info)

    def batch_create_core_browser_profile_tags_invoker(self, request):
        http_info = self._batch_create_core_browser_profile_tags_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _batch_create_core_browser_profile_tags_http_info(cls, request):
        http_info = {
            "method": "POST",
            "resource_path": "/v1/browser-profiles/{profile_id}/tags/create",
            "request_type": request.__class__.__name__,
            "response_type": "BatchCreateCoreBrowserProfileTagsResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'profile_id' in local_var_params:
            path_params['profile_id'] = local_var_params['profile_id']

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if 'body' in local_var_params:
            body = local_var_params['body']
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def batch_create_core_browser_tags(self, request):
        r"""批量添加浏览器标签

        该API用于批量添加浏览器标签。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for BatchCreateCoreBrowserTags
        :type request: :class:`huaweicloudsdkagentarts.v1.BatchCreateCoreBrowserTagsRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.BatchCreateCoreBrowserTagsResponse`
        """
        http_info = self._batch_create_core_browser_tags_http_info(request)
        return self._call_api(**http_info)

    def batch_create_core_browser_tags_invoker(self, request):
        http_info = self._batch_create_core_browser_tags_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _batch_create_core_browser_tags_http_info(cls, request):
        http_info = {
            "method": "POST",
            "resource_path": "/v1/browsers/{browser_id}/tags/create",
            "request_type": request.__class__.__name__,
            "response_type": "BatchCreateCoreBrowserTagsResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'browser_id' in local_var_params:
            path_params['browser_id'] = local_var_params['browser_id']

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if 'body' in local_var_params:
            body = local_var_params['body']
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def batch_create_core_code_interpreter_tags(self, request):
        r"""批量添加代码解释器标签

        该API用于批量添加代码解释器标签。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for BatchCreateCoreCodeInterpreterTags
        :type request: :class:`huaweicloudsdkagentarts.v1.BatchCreateCoreCodeInterpreterTagsRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.BatchCreateCoreCodeInterpreterTagsResponse`
        """
        http_info = self._batch_create_core_code_interpreter_tags_http_info(request)
        return self._call_api(**http_info)

    def batch_create_core_code_interpreter_tags_invoker(self, request):
        http_info = self._batch_create_core_code_interpreter_tags_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _batch_create_core_code_interpreter_tags_http_info(cls, request):
        http_info = {
            "method": "POST",
            "resource_path": "/v1/code-interpreters/{code_interpreter_id}/tags/create",
            "request_type": request.__class__.__name__,
            "response_type": "BatchCreateCoreCodeInterpreterTagsResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'code_interpreter_id' in local_var_params:
            path_params['code_interpreter_id'] = local_var_params['code_interpreter_id']

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if 'body' in local_var_params:
            body = local_var_params['body']
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def batch_create_core_environment_tags(self, request):
        r"""批量为Environment打资源标签

        该接口用于批量为运行环境打资源标签。
        **适用场景：**
        为运行环境资源批量添加标签。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for BatchCreateCoreEnvironmentTags
        :type request: :class:`huaweicloudsdkagentarts.v1.BatchCreateCoreEnvironmentTagsRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.BatchCreateCoreEnvironmentTagsResponse`
        """
        http_info = self._batch_create_core_environment_tags_http_info(request)
        return self._call_api(**http_info)

    def batch_create_core_environment_tags_invoker(self, request):
        http_info = self._batch_create_core_environment_tags_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _batch_create_core_environment_tags_http_info(cls, request):
        http_info = {
            "method": "POST",
            "resource_path": "/v1/environments/{environment_id}/tags/create",
            "request_type": request.__class__.__name__,
            "response_type": "BatchCreateCoreEnvironmentTagsResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'environment_id' in local_var_params:
            path_params['environment_id'] = local_var_params['environment_id']

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if 'body' in local_var_params:
            body = local_var_params['body']
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def batch_create_core_gateway_tags(self, request):
        r"""批量添加网关标签

        批量添加网关标签。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for BatchCreateCoreGatewayTags
        :type request: :class:`huaweicloudsdkagentarts.v1.BatchCreateCoreGatewayTagsRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.BatchCreateCoreGatewayTagsResponse`
        """
        http_info = self._batch_create_core_gateway_tags_http_info(request)
        return self._call_api(**http_info)

    def batch_create_core_gateway_tags_invoker(self, request):
        http_info = self._batch_create_core_gateway_tags_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _batch_create_core_gateway_tags_http_info(cls, request):
        http_info = {
            "method": "POST",
            "resource_path": "/v1/gateways/{gateway_id}/tags/create",
            "request_type": request.__class__.__name__,
            "response_type": "BatchCreateCoreGatewayTagsResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'gateway_id' in local_var_params:
            path_params['gateway_id'] = local_var_params['gateway_id']

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if 'body' in local_var_params:
            body = local_var_params['body']
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def batch_create_core_managed_agent_tags(self, request):
        r"""批量为ManagedAgent打资源标签

        该接口用于批量为托管智能体打资源标签。
        **适用场景：**
        为托管智能体资源批量添加标签。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for BatchCreateCoreManagedAgentTags
        :type request: :class:`huaweicloudsdkagentarts.v1.BatchCreateCoreManagedAgentTagsRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.BatchCreateCoreManagedAgentTagsResponse`
        """
        http_info = self._batch_create_core_managed_agent_tags_http_info(request)
        return self._call_api(**http_info)

    def batch_create_core_managed_agent_tags_invoker(self, request):
        http_info = self._batch_create_core_managed_agent_tags_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _batch_create_core_managed_agent_tags_http_info(cls, request):
        http_info = {
            "method": "POST",
            "resource_path": "/v1/managed-agents/{agent_id}/tags/create",
            "request_type": request.__class__.__name__,
            "response_type": "BatchCreateCoreManagedAgentTagsResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'agent_id' in local_var_params:
            path_params['agent_id'] = local_var_params['agent_id']

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if 'body' in local_var_params:
            body = local_var_params['body']
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def batch_create_core_runtime_endpoint_tags(self, request):
        r"""批量为RuntimeEndpoint打资源标签

        该接口用于批量为运行时访问方式打资源标签。
        **适用场景：**
        为运行时访问方式资源批量添加标签。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for BatchCreateCoreRuntimeEndpointTags
        :type request: :class:`huaweicloudsdkagentarts.v1.BatchCreateCoreRuntimeEndpointTagsRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.BatchCreateCoreRuntimeEndpointTagsResponse`
        """
        http_info = self._batch_create_core_runtime_endpoint_tags_http_info(request)
        return self._call_api(**http_info)

    def batch_create_core_runtime_endpoint_tags_invoker(self, request):
        http_info = self._batch_create_core_runtime_endpoint_tags_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _batch_create_core_runtime_endpoint_tags_http_info(cls, request):
        http_info = {
            "method": "POST",
            "resource_path": "/v1/runtime-endpoints/{endpoint_id}/tags/create",
            "request_type": request.__class__.__name__,
            "response_type": "BatchCreateCoreRuntimeEndpointTagsResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'endpoint_id' in local_var_params:
            path_params['endpoint_id'] = local_var_params['endpoint_id']

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if 'body' in local_var_params:
            body = local_var_params['body']
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def batch_create_core_runtime_tags(self, request):
        r"""批量为Runtime打资源标签

        该接口用于批量为运行时打资源标签。
        **适用场景：**
        为运行时资源批量添加标签。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for BatchCreateCoreRuntimeTags
        :type request: :class:`huaweicloudsdkagentarts.v1.BatchCreateCoreRuntimeTagsRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.BatchCreateCoreRuntimeTagsResponse`
        """
        http_info = self._batch_create_core_runtime_tags_http_info(request)
        return self._call_api(**http_info)

    def batch_create_core_runtime_tags_invoker(self, request):
        http_info = self._batch_create_core_runtime_tags_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _batch_create_core_runtime_tags_http_info(cls, request):
        http_info = {
            "method": "POST",
            "resource_path": "/v1/runtimes/{runtime_id}/tags/create",
            "request_type": request.__class__.__name__,
            "response_type": "BatchCreateCoreRuntimeTagsResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'runtime_id' in local_var_params:
            path_params['runtime_id'] = local_var_params['runtime_id']

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if 'body' in local_var_params:
            body = local_var_params['body']
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def batch_create_core_space_tags(self, request):
        r"""批量添加记忆库标签

        该接口用于批量为记忆库打资源标签。
        **适用场景：**
        为记忆库资源批量添加标签。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for BatchCreateCoreSpaceTags
        :type request: :class:`huaweicloudsdkagentarts.v1.BatchCreateCoreSpaceTagsRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.BatchCreateCoreSpaceTagsResponse`
        """
        http_info = self._batch_create_core_space_tags_http_info(request)
        return self._call_api(**http_info)

    def batch_create_core_space_tags_invoker(self, request):
        http_info = self._batch_create_core_space_tags_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _batch_create_core_space_tags_http_info(cls, request):
        http_info = {
            "method": "POST",
            "resource_path": "/v1/memory-space/{space_id}/tags/create",
            "request_type": request.__class__.__name__,
            "response_type": "BatchCreateCoreSpaceTagsResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'space_id' in local_var_params:
            path_params['space_id'] = local_var_params['space_id']

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if 'body' in local_var_params:
            body = local_var_params['body']
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def batch_create_custom_model_provider_tags(self, request):
        r"""批量添加模型提供商标签

        批量添加模型提供商标签。**适用场景：** 为模型提供商资源批量添加标签。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for BatchCreateCustomModelProviderTags
        :type request: :class:`huaweicloudsdkagentarts.v1.BatchCreateCustomModelProviderTagsRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.BatchCreateCustomModelProviderTagsResponse`
        """
        http_info = self._batch_create_custom_model_provider_tags_http_info(request)
        return self._call_api(**http_info)

    def batch_create_custom_model_provider_tags_invoker(self, request):
        http_info = self._batch_create_custom_model_provider_tags_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _batch_create_custom_model_provider_tags_http_info(cls, request):
        http_info = {
            "method": "POST",
            "resource_path": "/v1/custom-model-providers/{custom_model_provider_id}/tags/create",
            "request_type": request.__class__.__name__,
            "response_type": "BatchCreateCustomModelProviderTagsResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'custom_model_provider_id' in local_var_params:
            path_params['custom_model_provider_id'] = local_var_params['custom_model_provider_id']

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if 'body' in local_var_params:
            body = local_var_params['body']
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def batch_delete_core_browser_profile_tags(self, request):
        r"""批量删除浏览器配置标签

        该API用于批量删除浏览器配置标签。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for BatchDeleteCoreBrowserProfileTags
        :type request: :class:`huaweicloudsdkagentarts.v1.BatchDeleteCoreBrowserProfileTagsRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.BatchDeleteCoreBrowserProfileTagsResponse`
        """
        http_info = self._batch_delete_core_browser_profile_tags_http_info(request)
        return self._call_api(**http_info)

    def batch_delete_core_browser_profile_tags_invoker(self, request):
        http_info = self._batch_delete_core_browser_profile_tags_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _batch_delete_core_browser_profile_tags_http_info(cls, request):
        http_info = {
            "method": "POST",
            "resource_path": "/v1/browser-profiles/{profile_id}/tags/delete",
            "request_type": request.__class__.__name__,
            "response_type": "BatchDeleteCoreBrowserProfileTagsResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'profile_id' in local_var_params:
            path_params['profile_id'] = local_var_params['profile_id']

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if 'body' in local_var_params:
            body = local_var_params['body']
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def batch_delete_core_browser_tags(self, request):
        r"""批量删除浏览器标签

        该API用于批量删除浏览器标签。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for BatchDeleteCoreBrowserTags
        :type request: :class:`huaweicloudsdkagentarts.v1.BatchDeleteCoreBrowserTagsRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.BatchDeleteCoreBrowserTagsResponse`
        """
        http_info = self._batch_delete_core_browser_tags_http_info(request)
        return self._call_api(**http_info)

    def batch_delete_core_browser_tags_invoker(self, request):
        http_info = self._batch_delete_core_browser_tags_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _batch_delete_core_browser_tags_http_info(cls, request):
        http_info = {
            "method": "POST",
            "resource_path": "/v1/browsers/{browser_id}/tags/delete",
            "request_type": request.__class__.__name__,
            "response_type": "BatchDeleteCoreBrowserTagsResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'browser_id' in local_var_params:
            path_params['browser_id'] = local_var_params['browser_id']

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if 'body' in local_var_params:
            body = local_var_params['body']
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def batch_delete_core_code_interpreter_tags(self, request):
        r"""批量删除代码解释器标签

        该API用于批量删除代码解释器标签。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for BatchDeleteCoreCodeInterpreterTags
        :type request: :class:`huaweicloudsdkagentarts.v1.BatchDeleteCoreCodeInterpreterTagsRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.BatchDeleteCoreCodeInterpreterTagsResponse`
        """
        http_info = self._batch_delete_core_code_interpreter_tags_http_info(request)
        return self._call_api(**http_info)

    def batch_delete_core_code_interpreter_tags_invoker(self, request):
        http_info = self._batch_delete_core_code_interpreter_tags_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _batch_delete_core_code_interpreter_tags_http_info(cls, request):
        http_info = {
            "method": "POST",
            "resource_path": "/v1/code-interpreters/{code_interpreter_id}/tags/delete",
            "request_type": request.__class__.__name__,
            "response_type": "BatchDeleteCoreCodeInterpreterTagsResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'code_interpreter_id' in local_var_params:
            path_params['code_interpreter_id'] = local_var_params['code_interpreter_id']

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if 'body' in local_var_params:
            body = local_var_params['body']
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def batch_delete_core_environment_tags(self, request):
        r"""批量删除Environment资源标签

        该接口用于批量删除运行环境的资源标签。
        **适用场景：**
        为运行环境资源批量删除标签。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for BatchDeleteCoreEnvironmentTags
        :type request: :class:`huaweicloudsdkagentarts.v1.BatchDeleteCoreEnvironmentTagsRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.BatchDeleteCoreEnvironmentTagsResponse`
        """
        http_info = self._batch_delete_core_environment_tags_http_info(request)
        return self._call_api(**http_info)

    def batch_delete_core_environment_tags_invoker(self, request):
        http_info = self._batch_delete_core_environment_tags_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _batch_delete_core_environment_tags_http_info(cls, request):
        http_info = {
            "method": "POST",
            "resource_path": "/v1/environments/{environment_id}/tags/delete",
            "request_type": request.__class__.__name__,
            "response_type": "BatchDeleteCoreEnvironmentTagsResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'environment_id' in local_var_params:
            path_params['environment_id'] = local_var_params['environment_id']

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if 'body' in local_var_params:
            body = local_var_params['body']
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def batch_delete_core_gateway_tags(self, request):
        r"""批量删除网关标签

        批量删除网关标签。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for BatchDeleteCoreGatewayTags
        :type request: :class:`huaweicloudsdkagentarts.v1.BatchDeleteCoreGatewayTagsRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.BatchDeleteCoreGatewayTagsResponse`
        """
        http_info = self._batch_delete_core_gateway_tags_http_info(request)
        return self._call_api(**http_info)

    def batch_delete_core_gateway_tags_invoker(self, request):
        http_info = self._batch_delete_core_gateway_tags_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _batch_delete_core_gateway_tags_http_info(cls, request):
        http_info = {
            "method": "POST",
            "resource_path": "/v1/gateways/{gateway_id}/tags/delete",
            "request_type": request.__class__.__name__,
            "response_type": "BatchDeleteCoreGatewayTagsResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'gateway_id' in local_var_params:
            path_params['gateway_id'] = local_var_params['gateway_id']

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if 'body' in local_var_params:
            body = local_var_params['body']
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def batch_delete_core_managed_agent_tags(self, request):
        r"""批量删除ManagedAgent资源标签

        该接口用于批量删除托管智能体的资源标签。
        **适用场景：**
        为托管智能体资源批量删除标签。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for BatchDeleteCoreManagedAgentTags
        :type request: :class:`huaweicloudsdkagentarts.v1.BatchDeleteCoreManagedAgentTagsRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.BatchDeleteCoreManagedAgentTagsResponse`
        """
        http_info = self._batch_delete_core_managed_agent_tags_http_info(request)
        return self._call_api(**http_info)

    def batch_delete_core_managed_agent_tags_invoker(self, request):
        http_info = self._batch_delete_core_managed_agent_tags_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _batch_delete_core_managed_agent_tags_http_info(cls, request):
        http_info = {
            "method": "POST",
            "resource_path": "/v1/managed-agents/{agent_id}/tags/delete",
            "request_type": request.__class__.__name__,
            "response_type": "BatchDeleteCoreManagedAgentTagsResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'agent_id' in local_var_params:
            path_params['agent_id'] = local_var_params['agent_id']

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if 'body' in local_var_params:
            body = local_var_params['body']
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def batch_delete_core_runtime_endpoint_tags(self, request):
        r"""批量删除RuntimeEndpoint资源标签

        该接口用于批量删除运行时访问方式的资源标签。
        **适用场景：**
        为运行时访问方式资源批量删除标签。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for BatchDeleteCoreRuntimeEndpointTags
        :type request: :class:`huaweicloudsdkagentarts.v1.BatchDeleteCoreRuntimeEndpointTagsRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.BatchDeleteCoreRuntimeEndpointTagsResponse`
        """
        http_info = self._batch_delete_core_runtime_endpoint_tags_http_info(request)
        return self._call_api(**http_info)

    def batch_delete_core_runtime_endpoint_tags_invoker(self, request):
        http_info = self._batch_delete_core_runtime_endpoint_tags_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _batch_delete_core_runtime_endpoint_tags_http_info(cls, request):
        http_info = {
            "method": "POST",
            "resource_path": "/v1/runtime-endpoints/{endpoint_id}/tags/delete",
            "request_type": request.__class__.__name__,
            "response_type": "BatchDeleteCoreRuntimeEndpointTagsResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'endpoint_id' in local_var_params:
            path_params['endpoint_id'] = local_var_params['endpoint_id']

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if 'body' in local_var_params:
            body = local_var_params['body']
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def batch_delete_core_runtime_tags(self, request):
        r"""批量删除Runtime资源标签

        该接口用于批量删除运行时的资源标签。
        **适用场景：**
        为运行时资源批量删除标签。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for BatchDeleteCoreRuntimeTags
        :type request: :class:`huaweicloudsdkagentarts.v1.BatchDeleteCoreRuntimeTagsRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.BatchDeleteCoreRuntimeTagsResponse`
        """
        http_info = self._batch_delete_core_runtime_tags_http_info(request)
        return self._call_api(**http_info)

    def batch_delete_core_runtime_tags_invoker(self, request):
        http_info = self._batch_delete_core_runtime_tags_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _batch_delete_core_runtime_tags_http_info(cls, request):
        http_info = {
            "method": "POST",
            "resource_path": "/v1/runtimes/{runtime_id}/tags/delete",
            "request_type": request.__class__.__name__,
            "response_type": "BatchDeleteCoreRuntimeTagsResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'runtime_id' in local_var_params:
            path_params['runtime_id'] = local_var_params['runtime_id']

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if 'body' in local_var_params:
            body = local_var_params['body']
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def batch_delete_core_space_tags(self, request):
        r"""批量删除记忆库标签

        该接口用于批量删除记忆库的资源标签。
        **适用场景：**
        为记忆库资源批量删除标签。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for BatchDeleteCoreSpaceTags
        :type request: :class:`huaweicloudsdkagentarts.v1.BatchDeleteCoreSpaceTagsRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.BatchDeleteCoreSpaceTagsResponse`
        """
        http_info = self._batch_delete_core_space_tags_http_info(request)
        return self._call_api(**http_info)

    def batch_delete_core_space_tags_invoker(self, request):
        http_info = self._batch_delete_core_space_tags_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _batch_delete_core_space_tags_http_info(cls, request):
        http_info = {
            "method": "POST",
            "resource_path": "/v1/memory-space/{space_id}/tags/delete",
            "request_type": request.__class__.__name__,
            "response_type": "BatchDeleteCoreSpaceTagsResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'space_id' in local_var_params:
            path_params['space_id'] = local_var_params['space_id']

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if 'body' in local_var_params:
            body = local_var_params['body']
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def batch_delete_custom_model_provider_tags(self, request):
        r"""批量删除模型提供商标签

        批量删除模型提供商标签。**适用场景：** 为模型提供商资源批量删除标签。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for BatchDeleteCustomModelProviderTags
        :type request: :class:`huaweicloudsdkagentarts.v1.BatchDeleteCustomModelProviderTagsRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.BatchDeleteCustomModelProviderTagsResponse`
        """
        http_info = self._batch_delete_custom_model_provider_tags_http_info(request)
        return self._call_api(**http_info)

    def batch_delete_custom_model_provider_tags_invoker(self, request):
        http_info = self._batch_delete_custom_model_provider_tags_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _batch_delete_custom_model_provider_tags_http_info(cls, request):
        http_info = {
            "method": "POST",
            "resource_path": "/v1/custom-model-providers/{custom_model_provider_id}/tags/delete",
            "request_type": request.__class__.__name__,
            "response_type": "BatchDeleteCustomModelProviderTagsResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'custom_model_provider_id' in local_var_params:
            path_params['custom_model_provider_id'] = local_var_params['custom_model_provider_id']

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if 'body' in local_var_params:
            body = local_var_params['body']
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def batch_disassociate_model_proxies(self, request):
        r"""批量解绑模型代理

        批量解绑模型代理。当模型代理没有任何模型提供商关联时，会自动删除。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for BatchDisassociateModelProxies
        :type request: :class:`huaweicloudsdkagentarts.v1.BatchDisassociateModelProxiesRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.BatchDisassociateModelProxiesResponse`
        """
        http_info = self._batch_disassociate_model_proxies_http_info(request)
        return self._call_api(**http_info)

    def batch_disassociate_model_proxies_invoker(self, request):
        http_info = self._batch_disassociate_model_proxies_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _batch_disassociate_model_proxies_http_info(cls, request):
        http_info = {
            "method": "POST",
            "resource_path": "/v1/core/model-proxy-batch-disassociate",
            "request_type": request.__class__.__name__,
            "response_type": "BatchDisassociateModelProxiesResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if 'body' in local_var_params:
            body = local_var_params['body']
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def create_core_agent(self, request):
        r"""创建智能体

        创建一个新的智能体实例。智能体为最外层实体，整合模型、工具、技能、环境、身份、记忆等配置。
        **适用场景：**
        创建一个托管智能体，包含模型、工具集、技能、环境绑定、身份认证等完整配置。
        **架构说明：**
        智能体（做什么）与环境（在哪跑）正交解耦。创建智能体时需引用一个环境。
        **约束限制：**
        - identity_configuration（入站身份认证）创建后不可修改。
        - environment_id创建后可通过更新智能体接口切换，切换时要求新旧环境网络配置一致。
        - skills上限50个，来源于我的资产。
        - 模型依赖模型网关，选用等内容遵循模型管理模块定义。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for CreateCoreAgent
        :type request: :class:`huaweicloudsdkagentarts.v1.CreateCoreAgentRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.CreateCoreAgentResponse`
        """
        http_info = self._create_core_agent_http_info(request)
        return self._call_api(**http_info)

    def create_core_agent_invoker(self, request):
        http_info = self._create_core_agent_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _create_core_agent_http_info(cls, request):
        http_info = {
            "method": "POST",
            "resource_path": "/v1/core/agents",
            "request_type": request.__class__.__name__,
            "response_type": "CreateCoreAgentResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if 'body' in local_var_params:
            body = local_var_params['body']
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def create_core_browser(self, request):
        r"""创建浏览器

        该API用于创建一个浏览器。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for CreateCoreBrowser
        :type request: :class:`huaweicloudsdkagentarts.v1.CreateCoreBrowserRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.CreateCoreBrowserResponse`
        """
        http_info = self._create_core_browser_http_info(request)
        return self._call_api(**http_info)

    def create_core_browser_invoker(self, request):
        http_info = self._create_core_browser_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _create_core_browser_http_info(cls, request):
        http_info = {
            "method": "POST",
            "resource_path": "/v1/core/browsers",
            "request_type": request.__class__.__name__,
            "response_type": "CreateCoreBrowserResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if 'body' in local_var_params:
            body = local_var_params['body']
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def create_core_browser_profile(self, request):
        r"""创建浏览器配置

        该API用于创建一个浏览器配置。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for CreateCoreBrowserProfile
        :type request: :class:`huaweicloudsdkagentarts.v1.CreateCoreBrowserProfileRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.CreateCoreBrowserProfileResponse`
        """
        http_info = self._create_core_browser_profile_http_info(request)
        return self._call_api(**http_info)

    def create_core_browser_profile_invoker(self, request):
        http_info = self._create_core_browser_profile_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _create_core_browser_profile_http_info(cls, request):
        http_info = {
            "method": "POST",
            "resource_path": "/v1/core/browser-profiles",
            "request_type": request.__class__.__name__,
            "response_type": "CreateCoreBrowserProfileResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if 'body' in local_var_params:
            body = local_var_params['body']
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def create_core_code_interpreter(self, request):
        r"""创建代码解释器

        该API用于创建一个代码解释器。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for CreateCoreCodeInterpreter
        :type request: :class:`huaweicloudsdkagentarts.v1.CreateCoreCodeInterpreterRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.CreateCoreCodeInterpreterResponse`
        """
        http_info = self._create_core_code_interpreter_http_info(request)
        return self._call_api(**http_info)

    def create_core_code_interpreter_invoker(self, request):
        http_info = self._create_core_code_interpreter_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _create_core_code_interpreter_http_info(cls, request):
        http_info = {
            "method": "POST",
            "resource_path": "/v1/core/code-interpreters",
            "request_type": request.__class__.__name__,
            "response_type": "CreateCoreCodeInterpreterResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if 'body' in local_var_params:
            body = local_var_params['body']
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def create_core_environment(self, request):
        r"""创建环境

        创建一个新的环境实例。支持配置入网网关、出网配置和SessionStorage开关。
        **适用场景：**
        创建一个运行环境配置，定义入网网关ID、出网网络、SessionStorage开关。
        创建后的环境可被多个智能体引用，实现环境配置复用。
        **架构说明：**
        环境与智能体正交解耦，环境定义\&quot;智能体在哪里跑\&quot;，智能体定义\&quot;智能体做什么\&quot;。
        **约束限制：**
        - 环境可复用，可被多个智能体引用。
        - 未关联到智能体的环境支持修改。
        - 已关联到智能体的环境禁止修改。
        - 不支持版本。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for CreateCoreEnvironment
        :type request: :class:`huaweicloudsdkagentarts.v1.CreateCoreEnvironmentRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.CreateCoreEnvironmentResponse`
        """
        http_info = self._create_core_environment_http_info(request)
        return self._call_api(**http_info)

    def create_core_environment_invoker(self, request):
        http_info = self._create_core_environment_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _create_core_environment_http_info(cls, request):
        http_info = {
            "method": "POST",
            "resource_path": "/v1/core/environments",
            "request_type": request.__class__.__name__,
            "response_type": "CreateCoreEnvironmentResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if 'body' in local_var_params:
            body = local_var_params['body']
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def create_core_gateway(self, request):
        r"""创建网关

        使用指定配置创建一个新的网关。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for CreateCoreGateway
        :type request: :class:`huaweicloudsdkagentarts.v1.CreateCoreGatewayRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.CreateCoreGatewayResponse`
        """
        http_info = self._create_core_gateway_http_info(request)
        return self._call_api(**http_info)

    def create_core_gateway_invoker(self, request):
        http_info = self._create_core_gateway_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _create_core_gateway_http_info(cls, request):
        http_info = {
            "method": "POST",
            "resource_path": "/v1/core/gateways",
            "request_type": request.__class__.__name__,
            "response_type": "CreateCoreGatewayResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if 'body' in local_var_params:
            body = local_var_params['body']
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def create_core_gateway_target(self, request):
        r"""创建目标服务

        为指定网关创建目标服务。目标服务定义了网关可以连接的端点。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for CreateCoreGatewayTarget
        :type request: :class:`huaweicloudsdkagentarts.v1.CreateCoreGatewayTargetRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.CreateCoreGatewayTargetResponse`
        """
        http_info = self._create_core_gateway_target_http_info(request)
        return self._call_api(**http_info)

    def create_core_gateway_target_invoker(self, request):
        http_info = self._create_core_gateway_target_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _create_core_gateway_target_http_info(cls, request):
        http_info = {
            "method": "POST",
            "resource_path": "/v1/core/gateways/{gateway_id}/targets",
            "request_type": request.__class__.__name__,
            "response_type": "CreateCoreGatewayTargetResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'gateway_id' in local_var_params:
            path_params['gateway_id'] = local_var_params['gateway_id']

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if 'body' in local_var_params:
            body = local_var_params['body']
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def create_core_ingress(self, request):
        r"""创建网关

        该接口用于创建一个新的Ingress配置。
        **适用场景**：
        创建Agent运行时入口网关配置。
        **异步任务确认方式**：
        调用创建接口后，通过查询Ingress详情接口查询status字段，当status变为ACTIVE时表示创建成功，变为FAILED时表示创建失败。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for CreateCoreIngress
        :type request: :class:`huaweicloudsdkagentarts.v1.CreateCoreIngressRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.CreateCoreIngressResponse`
        """
        http_info = self._create_core_ingress_http_info(request)
        return self._call_api(**http_info)

    def create_core_ingress_invoker(self, request):
        http_info = self._create_core_ingress_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _create_core_ingress_http_info(cls, request):
        http_info = {
            "method": "POST",
            "resource_path": "/v1/core/ingresses",
            "request_type": request.__class__.__name__,
            "response_type": "CreateCoreIngressResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if 'body' in local_var_params:
            body = local_var_params['body']
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def create_core_ingress_network(self, request):
        r"""创建VPC入站网络

        该接口用于为某一个Agent网关ID创建指定VPC的入站网络。该接口会为该VPC创建对应网关的访问地址和域名。
        **适用场景：**
        Agent运行时需要在VPC网络内部调用场景下，为该VPC网络配置网关调用入口。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for CreateCoreIngressNetwork
        :type request: :class:`huaweicloudsdkagentarts.v1.CreateCoreIngressNetworkRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.CreateCoreIngressNetworkResponse`
        """
        http_info = self._create_core_ingress_network_http_info(request)
        return self._call_api(**http_info)

    def create_core_ingress_network_invoker(self, request):
        http_info = self._create_core_ingress_network_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _create_core_ingress_network_http_info(cls, request):
        http_info = {
            "method": "POST",
            "resource_path": "/v1/core/ingresses/{ingress_id}/vpc-networks",
            "request_type": request.__class__.__name__,
            "response_type": "CreateCoreIngressNetworkResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'ingress_id' in local_var_params:
            path_params['ingress_id'] = local_var_params['ingress_id']

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if 'body' in local_var_params:
            body = local_var_params['body']
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def create_core_knowledge_base(self, request):
        r"""创建知识库

        创建知识库。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for CreateCoreKnowledgeBase
        :type request: :class:`huaweicloudsdkagentarts.v1.CreateCoreKnowledgeBaseRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.CreateCoreKnowledgeBaseResponse`
        """
        http_info = self._create_core_knowledge_base_http_info(request)
        return self._call_api(**http_info)

    def create_core_knowledge_base_invoker(self, request):
        http_info = self._create_core_knowledge_base_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _create_core_knowledge_base_http_info(cls, request):
        http_info = {
            "method": "POST",
            "resource_path": "/v1/core/knowledge-bases",
            "request_type": request.__class__.__name__,
            "response_type": "CreateCoreKnowledgeBaseResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        query_params = []
        header_params = {}

        form_params = {}

        body = None
        if 'body' in local_var_params:
            body = local_var_params['body']
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = []

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def create_core_knowledge_base_doc(self, request):
        r"""上传知识库文档

        上传知识库文档，支持本地上传和OBS导入两种方式。本地上传需先调用"获取知识库文档本地上传地址"接口获取obs_path后上传文件，再调用本接口传入obs_path；OBS导入需配置OBS地址和委托。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for CreateCoreKnowledgeBaseDoc
        :type request: :class:`huaweicloudsdkagentarts.v1.CreateCoreKnowledgeBaseDocRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.CreateCoreKnowledgeBaseDocResponse`
        """
        http_info = self._create_core_knowledge_base_doc_http_info(request)
        return self._call_api(**http_info)

    def create_core_knowledge_base_doc_invoker(self, request):
        http_info = self._create_core_knowledge_base_doc_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _create_core_knowledge_base_doc_http_info(cls, request):
        http_info = {
            "method": "POST",
            "resource_path": "/v1/core/knowledge-bases/{knowledge_base_id}/docs",
            "request_type": request.__class__.__name__,
            "response_type": "CreateCoreKnowledgeBaseDocResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'knowledge_base_id' in local_var_params:
            path_params['knowledge_base_id'] = local_var_params['knowledge_base_id']

        query_params = []
        header_params = {}

        form_params = {}

        body = None
        if 'body' in local_var_params:
            body = local_var_params['body']
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = []

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def create_core_knowledge_base_doc_chunk(self, request):
        r"""新增知识文件的切片

        新增知识文件的切片。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for CreateCoreKnowledgeBaseDocChunk
        :type request: :class:`huaweicloudsdkagentarts.v1.CreateCoreKnowledgeBaseDocChunkRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.CreateCoreKnowledgeBaseDocChunkResponse`
        """
        http_info = self._create_core_knowledge_base_doc_chunk_http_info(request)
        return self._call_api(**http_info)

    def create_core_knowledge_base_doc_chunk_invoker(self, request):
        http_info = self._create_core_knowledge_base_doc_chunk_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _create_core_knowledge_base_doc_chunk_http_info(cls, request):
        http_info = {
            "method": "POST",
            "resource_path": "/v1/core/knowledge-bases/{knowledge_base_id}/docs/{doc_id}/chunks",
            "request_type": request.__class__.__name__,
            "response_type": "CreateCoreKnowledgeBaseDocChunkResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'knowledge_base_id' in local_var_params:
            path_params['knowledge_base_id'] = local_var_params['knowledge_base_id']

        if 'doc_id' in local_var_params:
            path_params['doc_id'] = local_var_params['doc_id']

        query_params = []
        header_params = {}

        form_params = {}

        body = None
        if 'body' in local_var_params:
            body = local_var_params['body']
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = []

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def create_core_runtime(self, request):
        r"""创建runtime

        该接口用于创建Agent运行时，支持为该运行时进行入站认证，网络访问，可观测配置等。该接口会同时创建运行时以及对应的初始版本。
        **适用场景：**
        部署一个已经开发完成的Agent应用。
        为Agent应用配置入站认证。
        为Agent应用配置入口和出口网络。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for CreateCoreRuntime
        :type request: :class:`huaweicloudsdkagentarts.v1.CreateCoreRuntimeRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.CreateCoreRuntimeResponse`
        """
        http_info = self._create_core_runtime_http_info(request)
        return self._call_api(**http_info)

    def create_core_runtime_invoker(self, request):
        http_info = self._create_core_runtime_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _create_core_runtime_http_info(cls, request):
        http_info = {
            "method": "POST",
            "resource_path": "/v1/core/runtimes",
            "request_type": request.__class__.__name__,
            "response_type": "CreateCoreRuntimeResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if 'body' in local_var_params:
            body = local_var_params['body']
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def create_core_runtime_endpoint(self, request):
        r"""创建runtime访问方式

        该接口用于为某一个具体的Agent运行时创建访问方式，支持为该访问方式绑定版本以及对应的灰度策略。
        **适用场景：**
        某一个具体的Agent运行时存在多个版本，通过配置访问方式来指定调用某一个具体版本。
        某一个具体的Agent运行时修改后需要进行灰度发布，通过配置访问方式，为老版本和新版本配置流量权重。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for CreateCoreRuntimeEndpoint
        :type request: :class:`huaweicloudsdkagentarts.v1.CreateCoreRuntimeEndpointRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.CreateCoreRuntimeEndpointResponse`
        """
        http_info = self._create_core_runtime_endpoint_http_info(request)
        return self._call_api(**http_info)

    def create_core_runtime_endpoint_invoker(self, request):
        http_info = self._create_core_runtime_endpoint_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _create_core_runtime_endpoint_http_info(cls, request):
        http_info = {
            "method": "POST",
            "resource_path": "/v1/core/runtimes/{runtime_id}/endpoints",
            "request_type": request.__class__.__name__,
            "response_type": "CreateCoreRuntimeEndpointResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'runtime_id' in local_var_params:
            path_params['runtime_id'] = local_var_params['runtime_id']

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if 'body' in local_var_params:
            body = local_var_params['body']
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def create_core_space(self, request):
        r"""创建Space

        创建新的记忆库，用于存放某一类业务的短长期记忆数据，包括访问方式、抽取策略、密钥绑定等相关配置。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for CreateCoreSpace
        :type request: :class:`huaweicloudsdkagentarts.v1.CreateCoreSpaceRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.CreateCoreSpaceResponse`
        """
        http_info = self._create_core_space_http_info(request)
        return self._call_api(**http_info)

    def create_core_space_invoker(self, request):
        http_info = self._create_core_space_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _create_core_space_http_info(cls, request):
        http_info = {
            "method": "POST",
            "resource_path": "/v1/core/spaces",
            "request_type": request.__class__.__name__,
            "response_type": "CreateCoreSpaceResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if 'body' in local_var_params:
            body = local_var_params['body']
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def create_core_space_api_key(self, request):
        r"""创建 API Key

        创建新的 API Key，用于数据面访问认证。
        API Key 先于 Space 创建，创建后通过 CreateSpace 的 api_key_id 参数绑定到 Space。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for CreateCoreSpaceApiKey
        :type request: :class:`huaweicloudsdkagentarts.v1.CreateCoreSpaceApiKeyRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.CreateCoreSpaceApiKeyResponse`
        """
        http_info = self._create_core_space_api_key_http_info(request)
        return self._call_api(**http_info)

    def create_core_space_api_key_invoker(self, request):
        http_info = self._create_core_space_api_key_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _create_core_space_api_key_http_info(cls, request):
        http_info = {
            "method": "POST",
            "resource_path": "/v1/core/space-keys",
            "request_type": request.__class__.__name__,
            "response_type": "CreateCoreSpaceApiKeyResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def create_core_space_customized_strategy(self, request):
        r"""创建自定义记忆策略

        为指定 Space 创建自定义记忆策略。
        需指定策略名称、类型及步骤列表。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for CreateCoreSpaceCustomizedStrategy
        :type request: :class:`huaweicloudsdkagentarts.v1.CreateCoreSpaceCustomizedStrategyRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.CreateCoreSpaceCustomizedStrategyResponse`
        """
        http_info = self._create_core_space_customized_strategy_http_info(request)
        return self._call_api(**http_info)

    def create_core_space_customized_strategy_invoker(self, request):
        http_info = self._create_core_space_customized_strategy_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _create_core_space_customized_strategy_http_info(cls, request):
        http_info = {
            "method": "POST",
            "resource_path": "/v1/core/spaces/{space_id}/strategies/customized",
            "request_type": request.__class__.__name__,
            "response_type": "CreateCoreSpaceCustomizedStrategyResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'space_id' in local_var_params:
            path_params['space_id'] = local_var_params['space_id']

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if 'body' in local_var_params:
            body = local_var_params['body']
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def create_core_space_export_job(self, request):
        r"""创建记忆导出任务

        将指定 Space 中的长期记忆按条件搜索并导出为指定格式文件。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for CreateCoreSpaceExportJob
        :type request: :class:`huaweicloudsdkagentarts.v1.CreateCoreSpaceExportJobRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.CreateCoreSpaceExportJobResponse`
        """
        http_info = self._create_core_space_export_job_http_info(request)
        return self._call_api(**http_info)

    def create_core_space_export_job_invoker(self, request):
        http_info = self._create_core_space_export_job_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _create_core_space_export_job_http_info(cls, request):
        http_info = {
            "method": "POST",
            "resource_path": "/v1/core/spaces/{space_id}/export",
            "request_type": request.__class__.__name__,
            "response_type": "CreateCoreSpaceExportJobResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'space_id' in local_var_params:
            path_params['space_id'] = local_var_params['space_id']

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if 'body' in local_var_params:
            body = local_var_params['body']
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def create_core_space_import_job(self, request):
        r"""创建记忆导入任务

        将指定格式文件内容导入到指定Space。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for CreateCoreSpaceImportJob
        :type request: :class:`huaweicloudsdkagentarts.v1.CreateCoreSpaceImportJobRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.CreateCoreSpaceImportJobResponse`
        """
        http_info = self._create_core_space_import_job_http_info(request)
        return self._call_api(**http_info)

    def create_core_space_import_job_invoker(self, request):
        http_info = self._create_core_space_import_job_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _create_core_space_import_job_http_info(cls, request):
        http_info = {
            "method": "POST",
            "resource_path": "/v1/core/spaces/{space_id}/import",
            "request_type": request.__class__.__name__,
            "response_type": "CreateCoreSpaceImportJobResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'space_id' in local_var_params:
            path_params['space_id'] = local_var_params['space_id']

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if 'body' in local_var_params:
            body = local_var_params['body']
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def create_custom_model_provider(self, request):
        r"""创建模型提供商

        使用指定配置创建一个新的模型提供商。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for CreateCustomModelProvider
        :type request: :class:`huaweicloudsdkagentarts.v1.CreateCustomModelProviderRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.CreateCustomModelProviderResponse`
        """
        http_info = self._create_custom_model_provider_http_info(request)
        return self._call_api(**http_info)

    def create_custom_model_provider_invoker(self, request):
        http_info = self._create_custom_model_provider_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _create_custom_model_provider_http_info(cls, request):
        http_info = {
            "method": "POST",
            "resource_path": "/v1/core/custom-model-providers",
            "request_type": request.__class__.__name__,
            "response_type": "CreateCustomModelProviderResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if 'body' in local_var_params:
            body = local_var_params['body']
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def create_custom_model_provider_model(self, request):
        r"""创建模型服务

        使用指定配置创建一个新的模型。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for CreateCustomModelProviderModel
        :type request: :class:`huaweicloudsdkagentarts.v1.CreateCustomModelProviderModelRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.CreateCustomModelProviderModelResponse`
        """
        http_info = self._create_custom_model_provider_model_http_info(request)
        return self._call_api(**http_info)

    def create_custom_model_provider_model_invoker(self, request):
        http_info = self._create_custom_model_provider_model_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _create_custom_model_provider_model_http_info(cls, request):
        http_info = {
            "method": "POST",
            "resource_path": "/v1/core/custom-model-providers/{custom_model_provider_id}/models",
            "request_type": request.__class__.__name__,
            "response_type": "CreateCustomModelProviderModelResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'custom_model_provider_id' in local_var_params:
            path_params['custom_model_provider_id'] = local_var_params['custom_model_provider_id']

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if 'body' in local_var_params:
            body = local_var_params['body']
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def create_model_proxy(self, request):
        r"""创建模型代理

        创建模型代理。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for CreateModelProxy
        :type request: :class:`huaweicloudsdkagentarts.v1.CreateModelProxyRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.CreateModelProxyResponse`
        """
        http_info = self._create_model_proxy_http_info(request)
        return self._call_api(**http_info)

    def create_model_proxy_invoker(self, request):
        http_info = self._create_model_proxy_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _create_model_proxy_http_info(cls, request):
        http_info = {
            "method": "POST",
            "resource_path": "/v1/core/model-proxy",
            "request_type": request.__class__.__name__,
            "response_type": "CreateModelProxyResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if 'body' in local_var_params:
            body = local_var_params['body']
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def delete_core_agent(self, request):
        r"""删除智能体

        根据agent_id删除智能体。
        **适用场景：**
        删除不再需要的智能体实例。
        **约束限制**：
        当存在活跃Session引用该智能体时，删除操作将被拒绝，需先终止或等待Session结束。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for DeleteCoreAgent
        :type request: :class:`huaweicloudsdkagentarts.v1.DeleteCoreAgentRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.DeleteCoreAgentResponse`
        """
        http_info = self._delete_core_agent_http_info(request)
        return self._call_api(**http_info)

    def delete_core_agent_invoker(self, request):
        http_info = self._delete_core_agent_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _delete_core_agent_http_info(cls, request):
        http_info = {
            "method": "DELETE",
            "resource_path": "/v1/core/agents/{agent_id}",
            "request_type": request.__class__.__name__,
            "response_type": "DeleteCoreAgentResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'agent_id' in local_var_params:
            path_params['agent_id'] = local_var_params['agent_id']

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def delete_core_browser(self, request):
        r"""删除浏览器

        删除指定的浏览器。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for DeleteCoreBrowser
        :type request: :class:`huaweicloudsdkagentarts.v1.DeleteCoreBrowserRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.DeleteCoreBrowserResponse`
        """
        http_info = self._delete_core_browser_http_info(request)
        return self._call_api(**http_info)

    def delete_core_browser_invoker(self, request):
        http_info = self._delete_core_browser_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _delete_core_browser_http_info(cls, request):
        http_info = {
            "method": "DELETE",
            "resource_path": "/v1/core/browsers/{browser_id}",
            "request_type": request.__class__.__name__,
            "response_type": "DeleteCoreBrowserResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'browser_id' in local_var_params:
            path_params['browser_id'] = local_var_params['browser_id']

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def delete_core_browser_profile(self, request):
        r"""删除浏览器配置

        删除指定的浏览器配置。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for DeleteCoreBrowserProfile
        :type request: :class:`huaweicloudsdkagentarts.v1.DeleteCoreBrowserProfileRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.DeleteCoreBrowserProfileResponse`
        """
        http_info = self._delete_core_browser_profile_http_info(request)
        return self._call_api(**http_info)

    def delete_core_browser_profile_invoker(self, request):
        http_info = self._delete_core_browser_profile_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _delete_core_browser_profile_http_info(cls, request):
        http_info = {
            "method": "DELETE",
            "resource_path": "/v1/core/browser-profiles/{profile_id}",
            "request_type": request.__class__.__name__,
            "response_type": "DeleteCoreBrowserProfileResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'profile_id' in local_var_params:
            path_params['profile_id'] = local_var_params['profile_id']

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def delete_core_code_interpreter(self, request):
        r"""删除代码解释器

        删除指定的代码解释器。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for DeleteCoreCodeInterpreter
        :type request: :class:`huaweicloudsdkagentarts.v1.DeleteCoreCodeInterpreterRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.DeleteCoreCodeInterpreterResponse`
        """
        http_info = self._delete_core_code_interpreter_http_info(request)
        return self._call_api(**http_info)

    def delete_core_code_interpreter_invoker(self, request):
        http_info = self._delete_core_code_interpreter_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _delete_core_code_interpreter_http_info(cls, request):
        http_info = {
            "method": "DELETE",
            "resource_path": "/v1/core/code-interpreters/{code_interpreter_id}",
            "request_type": request.__class__.__name__,
            "response_type": "DeleteCoreCodeInterpreterResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'code_interpreter_id' in local_var_params:
            path_params['code_interpreter_id'] = local_var_params['code_interpreter_id']

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def delete_core_environment(self, request):
        r"""删除环境

        根据environment_id删除环境。
        **适用场景：**
        删除不再需要的环境实例。
        **约束限制**：
        当存在智能体引用该环境时，删除操作将被拒绝，需先解除关联（删除或修改智能体）。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for DeleteCoreEnvironment
        :type request: :class:`huaweicloudsdkagentarts.v1.DeleteCoreEnvironmentRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.DeleteCoreEnvironmentResponse`
        """
        http_info = self._delete_core_environment_http_info(request)
        return self._call_api(**http_info)

    def delete_core_environment_invoker(self, request):
        http_info = self._delete_core_environment_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _delete_core_environment_http_info(cls, request):
        http_info = {
            "method": "DELETE",
            "resource_path": "/v1/core/environments/{environment_id}",
            "request_type": request.__class__.__name__,
            "response_type": "DeleteCoreEnvironmentResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'environment_id' in local_var_params:
            path_params['environment_id'] = local_var_params['environment_id']

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def delete_core_gateway(self, request):
        r"""删除网关

        永久删除指定 ID 的网关。此操作无法撤销。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for DeleteCoreGateway
        :type request: :class:`huaweicloudsdkagentarts.v1.DeleteCoreGatewayRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.DeleteCoreGatewayResponse`
        """
        http_info = self._delete_core_gateway_http_info(request)
        return self._call_api(**http_info)

    def delete_core_gateway_invoker(self, request):
        http_info = self._delete_core_gateway_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _delete_core_gateway_http_info(cls, request):
        http_info = {
            "method": "DELETE",
            "resource_path": "/v1/core/gateways/{gateway_id}",
            "request_type": request.__class__.__name__,
            "response_type": "DeleteCoreGatewayResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'gateway_id' in local_var_params:
            path_params['gateway_id'] = local_var_params['gateway_id']

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def delete_core_gateway_target(self, request):
        r"""删除目标服务

        永久删除指定目标服务。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for DeleteCoreGatewayTarget
        :type request: :class:`huaweicloudsdkagentarts.v1.DeleteCoreGatewayTargetRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.DeleteCoreGatewayTargetResponse`
        """
        http_info = self._delete_core_gateway_target_http_info(request)
        return self._call_api(**http_info)

    def delete_core_gateway_target_invoker(self, request):
        http_info = self._delete_core_gateway_target_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _delete_core_gateway_target_http_info(cls, request):
        http_info = {
            "method": "DELETE",
            "resource_path": "/v1/core/gateways/{gateway_id}/targets/{target_id}",
            "request_type": request.__class__.__name__,
            "response_type": "DeleteCoreGatewayTargetResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'gateway_id' in local_var_params:
            path_params['gateway_id'] = local_var_params['gateway_id']
        if 'target_id' in local_var_params:
            path_params['target_id'] = local_var_params['target_id']

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def delete_core_ingress(self, request):
        r"""删除网关

        该接口用于根据ingress_id删除Ingress配置。（异步接口）
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for DeleteCoreIngress
        :type request: :class:`huaweicloudsdkagentarts.v1.DeleteCoreIngressRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.DeleteCoreIngressResponse`
        """
        http_info = self._delete_core_ingress_http_info(request)
        return self._call_api(**http_info)

    def delete_core_ingress_invoker(self, request):
        http_info = self._delete_core_ingress_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _delete_core_ingress_http_info(cls, request):
        http_info = {
            "method": "DELETE",
            "resource_path": "/v1/core/ingresses/{ingress_id}",
            "request_type": request.__class__.__name__,
            "response_type": "DeleteCoreIngressResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'ingress_id' in local_var_params:
            path_params['ingress_id'] = local_var_params['ingress_id']

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def delete_core_ingress_network(self, request):
        r"""删除VPC入站网络

        该接口用于根据网关ID以及入站网络ID异步删除某一个具体的Agent网关入站网络。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for DeleteCoreIngressNetwork
        :type request: :class:`huaweicloudsdkagentarts.v1.DeleteCoreIngressNetworkRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.DeleteCoreIngressNetworkResponse`
        """
        http_info = self._delete_core_ingress_network_http_info(request)
        return self._call_api(**http_info)

    def delete_core_ingress_network_invoker(self, request):
        http_info = self._delete_core_ingress_network_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _delete_core_ingress_network_http_info(cls, request):
        http_info = {
            "method": "DELETE",
            "resource_path": "/v1/core/ingresses/{ingress_id}/vpc-networks/{vpc_ingress_network_id}",
            "request_type": request.__class__.__name__,
            "response_type": "DeleteCoreIngressNetworkResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'ingress_id' in local_var_params:
            path_params['ingress_id'] = local_var_params['ingress_id']
        if 'vpc_ingress_network_id' in local_var_params:
            path_params['vpc_ingress_network_id'] = local_var_params['vpc_ingress_network_id']

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def delete_core_knowledge_base(self, request):
        r"""删除知识库

        删除知识库。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for DeleteCoreKnowledgeBase
        :type request: :class:`huaweicloudsdkagentarts.v1.DeleteCoreKnowledgeBaseRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.DeleteCoreKnowledgeBaseResponse`
        """
        http_info = self._delete_core_knowledge_base_http_info(request)
        return self._call_api(**http_info)

    def delete_core_knowledge_base_invoker(self, request):
        http_info = self._delete_core_knowledge_base_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _delete_core_knowledge_base_http_info(cls, request):
        http_info = {
            "method": "DELETE",
            "resource_path": "/v1/core/knowledge-bases/{knowledge_base_id}",
            "request_type": request.__class__.__name__,
            "response_type": "DeleteCoreKnowledgeBaseResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'knowledge_base_id' in local_var_params:
            path_params['knowledge_base_id'] = local_var_params['knowledge_base_id']

        query_params = []
        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = []

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def delete_core_knowledge_base_doc(self, request):
        r"""删除知识库文档

        删除知识库文档。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for DeleteCoreKnowledgeBaseDoc
        :type request: :class:`huaweicloudsdkagentarts.v1.DeleteCoreKnowledgeBaseDocRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.DeleteCoreKnowledgeBaseDocResponse`
        """
        http_info = self._delete_core_knowledge_base_doc_http_info(request)
        return self._call_api(**http_info)

    def delete_core_knowledge_base_doc_invoker(self, request):
        http_info = self._delete_core_knowledge_base_doc_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _delete_core_knowledge_base_doc_http_info(cls, request):
        http_info = {
            "method": "DELETE",
            "resource_path": "/v1/core/knowledge-bases/{knowledge_base_id}/docs/{doc_id}",
            "request_type": request.__class__.__name__,
            "response_type": "DeleteCoreKnowledgeBaseDocResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'knowledge_base_id' in local_var_params:
            path_params['knowledge_base_id'] = local_var_params['knowledge_base_id']

        if 'doc_id' in local_var_params:
            path_params['doc_id'] = local_var_params['doc_id']

        query_params = []
        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = []

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def delete_core_knowledge_base_doc_chunk(self, request):
        r"""删除知识文件的切片

        删除知识文件的切片。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for DeleteCoreKnowledgeBaseDocChunk
        :type request: :class:`huaweicloudsdkagentarts.v1.DeleteCoreKnowledgeBaseDocChunkRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.DeleteCoreKnowledgeBaseDocChunkResponse`
        """
        http_info = self._delete_core_knowledge_base_doc_chunk_http_info(request)
        return self._call_api(**http_info)

    def delete_core_knowledge_base_doc_chunk_invoker(self, request):
        http_info = self._delete_core_knowledge_base_doc_chunk_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _delete_core_knowledge_base_doc_chunk_http_info(cls, request):
        http_info = {
            "method": "DELETE",
            "resource_path": "/v1/core/knowledge-bases/{knowledge_base_id}/docs/{doc_id}/chunks/{chunk_id}",
            "request_type": request.__class__.__name__,
            "response_type": "DeleteCoreKnowledgeBaseDocChunkResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'knowledge_base_id' in local_var_params:
            path_params['knowledge_base_id'] = local_var_params['knowledge_base_id']

        if 'doc_id' in local_var_params:
            path_params['doc_id'] = local_var_params['doc_id']

        if 'chunk_id' in local_var_params:
            path_params['chunk_id'] = local_var_params['chunk_id']

        query_params = []
        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = []

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def delete_core_runtime(self, request):
        r"""删除runtime

        该接口用于根据Agent运行时ID删除对应的Agent运行时。该接口会删除运行时及其关联的所有版本和访问方式记录。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for DeleteCoreRuntime
        :type request: :class:`huaweicloudsdkagentarts.v1.DeleteCoreRuntimeRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.DeleteCoreRuntimeResponse`
        """
        http_info = self._delete_core_runtime_http_info(request)
        return self._call_api(**http_info)

    def delete_core_runtime_invoker(self, request):
        http_info = self._delete_core_runtime_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _delete_core_runtime_http_info(cls, request):
        http_info = {
            "method": "DELETE",
            "resource_path": "/v1/core/runtimes/{runtime_id}",
            "request_type": request.__class__.__name__,
            "response_type": "DeleteCoreRuntimeResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'runtime_id' in local_var_params:
            path_params['runtime_id'] = local_var_params['runtime_id']

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def delete_core_runtime_endpoint(self, request):
        r"""删除runtime访问方式

        该接口用于根据Agent运行时ID以及访问方式ID删除对应的Agent运行时访问方式。访问方式删除后无法通过该访问方式进行Agent调用。
        **适用场景：**
        删除某一个具体的Agent运行时访问方式及其相关记录。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for DeleteCoreRuntimeEndpoint
        :type request: :class:`huaweicloudsdkagentarts.v1.DeleteCoreRuntimeEndpointRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.DeleteCoreRuntimeEndpointResponse`
        """
        http_info = self._delete_core_runtime_endpoint_http_info(request)
        return self._call_api(**http_info)

    def delete_core_runtime_endpoint_invoker(self, request):
        http_info = self._delete_core_runtime_endpoint_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _delete_core_runtime_endpoint_http_info(cls, request):
        http_info = {
            "method": "DELETE",
            "resource_path": "/v1/core/runtimes/{runtime_id}/endpoints/{endpoint_id}",
            "request_type": request.__class__.__name__,
            "response_type": "DeleteCoreRuntimeEndpointResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'runtime_id' in local_var_params:
            path_params['runtime_id'] = local_var_params['runtime_id']
        if 'endpoint_id' in local_var_params:
            path_params['endpoint_id'] = local_var_params['endpoint_id']

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def delete_core_space(self, request):
        r"""删除记忆库

        删除记忆库，将清空所有记忆数据和配置，不可恢复。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for DeleteCoreSpace
        :type request: :class:`huaweicloudsdkagentarts.v1.DeleteCoreSpaceRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.DeleteCoreSpaceResponse`
        """
        http_info = self._delete_core_space_http_info(request)
        return self._call_api(**http_info)

    def delete_core_space_invoker(self, request):
        http_info = self._delete_core_space_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _delete_core_space_http_info(cls, request):
        http_info = {
            "method": "DELETE",
            "resource_path": "/v1/core/spaces/{space_id}",
            "request_type": request.__class__.__name__,
            "response_type": "DeleteCoreSpaceResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'space_id' in local_var_params:
            path_params['space_id'] = local_var_params['space_id']

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def delete_core_space_customized_strategy(self, request):
        r"""删除自定义记忆策略

        删除指定Space下的自定义记忆策略，不可恢复。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for DeleteCoreSpaceCustomizedStrategy
        :type request: :class:`huaweicloudsdkagentarts.v1.DeleteCoreSpaceCustomizedStrategyRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.DeleteCoreSpaceCustomizedStrategyResponse`
        """
        http_info = self._delete_core_space_customized_strategy_http_info(request)
        return self._call_api(**http_info)

    def delete_core_space_customized_strategy_invoker(self, request):
        http_info = self._delete_core_space_customized_strategy_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _delete_core_space_customized_strategy_http_info(cls, request):
        http_info = {
            "method": "DELETE",
            "resource_path": "/v1/core/spaces/{space_id}/strategies/customized/{strategy_id}",
            "request_type": request.__class__.__name__,
            "response_type": "DeleteCoreSpaceCustomizedStrategyResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'space_id' in local_var_params:
            path_params['space_id'] = local_var_params['space_id']
        if 'strategy_id' in local_var_params:
            path_params['strategy_id'] = local_var_params['strategy_id']

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def delete_core_space_job(self, request):
        r"""删除异步任务

        删除指定的异步任务。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for DeleteCoreSpaceJob
        :type request: :class:`huaweicloudsdkagentarts.v1.DeleteCoreSpaceJobRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.DeleteCoreSpaceJobResponse`
        """
        http_info = self._delete_core_space_job_http_info(request)
        return self._call_api(**http_info)

    def delete_core_space_job_invoker(self, request):
        http_info = self._delete_core_space_job_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _delete_core_space_job_http_info(cls, request):
        http_info = {
            "method": "DELETE",
            "resource_path": "/v1/core/spaces/{space_id}/jobs/{job_id}",
            "request_type": request.__class__.__name__,
            "response_type": "DeleteCoreSpaceJobResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'space_id' in local_var_params:
            path_params['space_id'] = local_var_params['space_id']
        if 'job_id' in local_var_params:
            path_params['job_id'] = local_var_params['job_id']

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def delete_custom_model_provider(self, request):
        r"""删除模型提供商

        永久删除指定ID的模型提供商。此操作无法撤销。当模型提供商关联了模型代理时，无法删除，请先解绑模型代理。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for DeleteCustomModelProvider
        :type request: :class:`huaweicloudsdkagentarts.v1.DeleteCustomModelProviderRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.DeleteCustomModelProviderResponse`
        """
        http_info = self._delete_custom_model_provider_http_info(request)
        return self._call_api(**http_info)

    def delete_custom_model_provider_invoker(self, request):
        http_info = self._delete_custom_model_provider_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _delete_custom_model_provider_http_info(cls, request):
        http_info = {
            "method": "DELETE",
            "resource_path": "/v1/core/custom-model-providers/{custom_model_provider_id}",
            "request_type": request.__class__.__name__,
            "response_type": "DeleteCustomModelProviderResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'custom_model_provider_id' in local_var_params:
            path_params['custom_model_provider_id'] = local_var_params['custom_model_provider_id']

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def delete_custom_model_provider_model(self, request):
        r"""删除模型服务

        永久删除指定ID的模型。此操作无法撤销。当其所属的模型提供商关联了模型代理时，至少保留一个模型。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for DeleteCustomModelProviderModel
        :type request: :class:`huaweicloudsdkagentarts.v1.DeleteCustomModelProviderModelRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.DeleteCustomModelProviderModelResponse`
        """
        http_info = self._delete_custom_model_provider_model_http_info(request)
        return self._call_api(**http_info)

    def delete_custom_model_provider_model_invoker(self, request):
        http_info = self._delete_custom_model_provider_model_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _delete_custom_model_provider_model_http_info(cls, request):
        http_info = {
            "method": "DELETE",
            "resource_path": "/v1/core/custom-model-providers/{custom_model_provider_id}/models/{model_id}",
            "request_type": request.__class__.__name__,
            "response_type": "DeleteCustomModelProviderModelResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'model_id' in local_var_params:
            path_params['model_id'] = local_var_params['model_id']
        if 'custom_model_provider_id' in local_var_params:
            path_params['custom_model_provider_id'] = local_var_params['custom_model_provider_id']

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def generate_core_knowledge_base_doc_upload_address(self, request):
        r"""获取知识库文档本地上传地址

        获取知识库文档本地上传地址，返回OBS预签地址用于客户端直接上传文件。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for GenerateCoreKnowledgeBaseDocUploadAddress
        :type request: :class:`huaweicloudsdkagentarts.v1.GenerateCoreKnowledgeBaseDocUploadAddressRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.GenerateCoreKnowledgeBaseDocUploadAddressResponse`
        """
        http_info = self._generate_core_knowledge_base_doc_upload_address_http_info(request)
        return self._call_api(**http_info)

    def generate_core_knowledge_base_doc_upload_address_invoker(self, request):
        http_info = self._generate_core_knowledge_base_doc_upload_address_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _generate_core_knowledge_base_doc_upload_address_http_info(cls, request):
        http_info = {
            "method": "POST",
            "resource_path": "/v1/core/knowledge-bases/{knowledge_base_id}/doc-upload-url",
            "request_type": request.__class__.__name__,
            "response_type": "GenerateCoreKnowledgeBaseDocUploadAddressResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'knowledge_base_id' in local_var_params:
            path_params['knowledge_base_id'] = local_var_params['knowledge_base_id']

        query_params = []
        header_params = {}

        form_params = {}

        body = None
        if 'body' in local_var_params:
            body = local_var_params['body']
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = []

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def list_all_core_browser_profile_tags(self, request):
        r"""查询账号下所有浏览器配置标签列表

        该API用于查询账号下所有浏览器配置标签列表。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for ListAllCoreBrowserProfileTags
        :type request: :class:`huaweicloudsdkagentarts.v1.ListAllCoreBrowserProfileTagsRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.ListAllCoreBrowserProfileTagsResponse`
        """
        http_info = self._list_all_core_browser_profile_tags_http_info(request)
        return self._call_api(**http_info)

    def list_all_core_browser_profile_tags_invoker(self, request):
        http_info = self._list_all_core_browser_profile_tags_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _list_all_core_browser_profile_tags_http_info(cls, request):
        http_info = {
            "method": "GET",
            "resource_path": "/v1/browser-profiles/tags",
            "request_type": request.__class__.__name__,
            "response_type": "ListAllCoreBrowserProfileTagsResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}

        query_params = []
        if 'limit' in local_var_params:
            query_params.append(('limit', local_var_params['limit']))
        if 'offset' in local_var_params:
            query_params.append(('offset', local_var_params['offset']))

        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def list_all_core_browser_tags(self, request):
        r"""查询账号下所有浏览器标签列表

        该API用于查询账号下所有浏览器标签列表。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for ListAllCoreBrowserTags
        :type request: :class:`huaweicloudsdkagentarts.v1.ListAllCoreBrowserTagsRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.ListAllCoreBrowserTagsResponse`
        """
        http_info = self._list_all_core_browser_tags_http_info(request)
        return self._call_api(**http_info)

    def list_all_core_browser_tags_invoker(self, request):
        http_info = self._list_all_core_browser_tags_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _list_all_core_browser_tags_http_info(cls, request):
        http_info = {
            "method": "GET",
            "resource_path": "/v1/browsers/tags",
            "request_type": request.__class__.__name__,
            "response_type": "ListAllCoreBrowserTagsResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}

        query_params = []
        if 'limit' in local_var_params:
            query_params.append(('limit', local_var_params['limit']))
        if 'offset' in local_var_params:
            query_params.append(('offset', local_var_params['offset']))

        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def list_all_core_code_interpreter_tags(self, request):
        r"""查询账号下所有代码解释器标签列表

        该API用于查询账号下所有代码解释器标签列表。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for ListAllCoreCodeInterpreterTags
        :type request: :class:`huaweicloudsdkagentarts.v1.ListAllCoreCodeInterpreterTagsRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.ListAllCoreCodeInterpreterTagsResponse`
        """
        http_info = self._list_all_core_code_interpreter_tags_http_info(request)
        return self._call_api(**http_info)

    def list_all_core_code_interpreter_tags_invoker(self, request):
        http_info = self._list_all_core_code_interpreter_tags_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _list_all_core_code_interpreter_tags_http_info(cls, request):
        http_info = {
            "method": "GET",
            "resource_path": "/v1/code-interpreters/tags",
            "request_type": request.__class__.__name__,
            "response_type": "ListAllCoreCodeInterpreterTagsResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}

        query_params = []
        if 'limit' in local_var_params:
            query_params.append(('limit', local_var_params['limit']))
        if 'offset' in local_var_params:
            query_params.append(('offset', local_var_params['offset']))

        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def list_all_core_environment_tags(self, request):
        r"""查询账号下所有Environment标签列表

        该接口用于查询本账号下所有运行环境资源的标签列表。
        **适用场景：**
        查询账号下所有运行环境资源的标签列表。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for ListAllCoreEnvironmentTags
        :type request: :class:`huaweicloudsdkagentarts.v1.ListAllCoreEnvironmentTagsRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.ListAllCoreEnvironmentTagsResponse`
        """
        http_info = self._list_all_core_environment_tags_http_info(request)
        return self._call_api(**http_info)

    def list_all_core_environment_tags_invoker(self, request):
        http_info = self._list_all_core_environment_tags_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _list_all_core_environment_tags_http_info(cls, request):
        http_info = {
            "method": "GET",
            "resource_path": "/v1/environments/tags",
            "request_type": request.__class__.__name__,
            "response_type": "ListAllCoreEnvironmentTagsResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}

        query_params = []
        if 'offset' in local_var_params:
            query_params.append(('offset', local_var_params['offset']))
        if 'limit' in local_var_params:
            query_params.append(('limit', local_var_params['limit']))

        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def list_all_core_gateway_tags(self, request):
        r"""查询账号下所有网关标签列表

        查询账号下所有网关标签列表。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for ListAllCoreGatewayTags
        :type request: :class:`huaweicloudsdkagentarts.v1.ListAllCoreGatewayTagsRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.ListAllCoreGatewayTagsResponse`
        """
        http_info = self._list_all_core_gateway_tags_http_info(request)
        return self._call_api(**http_info)

    def list_all_core_gateway_tags_invoker(self, request):
        http_info = self._list_all_core_gateway_tags_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _list_all_core_gateway_tags_http_info(cls, request):
        http_info = {
            "method": "GET",
            "resource_path": "/v1/gateways/tags",
            "request_type": request.__class__.__name__,
            "response_type": "ListAllCoreGatewayTagsResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}

        query_params = []
        if 'offset' in local_var_params:
            query_params.append(('offset', local_var_params['offset']))
        if 'limit' in local_var_params:
            query_params.append(('limit', local_var_params['limit']))

        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def list_all_core_managed_agent_tags(self, request):
        r"""查询账号下所有ManagedAgent标签列表

        该接口用于查询本账号下所有托管智能体资源的标签列表。
        **适用场景：**
        查询账号下所有托管智能体资源资源的标签列表。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for ListAllCoreManagedAgentTags
        :type request: :class:`huaweicloudsdkagentarts.v1.ListAllCoreManagedAgentTagsRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.ListAllCoreManagedAgentTagsResponse`
        """
        http_info = self._list_all_core_managed_agent_tags_http_info(request)
        return self._call_api(**http_info)

    def list_all_core_managed_agent_tags_invoker(self, request):
        http_info = self._list_all_core_managed_agent_tags_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _list_all_core_managed_agent_tags_http_info(cls, request):
        http_info = {
            "method": "GET",
            "resource_path": "/v1/managed-agents/tags",
            "request_type": request.__class__.__name__,
            "response_type": "ListAllCoreManagedAgentTagsResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}

        query_params = []
        if 'offset' in local_var_params:
            query_params.append(('offset', local_var_params['offset']))
        if 'limit' in local_var_params:
            query_params.append(('limit', local_var_params['limit']))

        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def list_all_core_runtime_endpoint_tags(self, request):
        r"""查询账号下所有RuntimeEndpoint标签列表

        该接口用于查询本账号下所有运行时访问方式资源的标签列表。
        **适用场景：**
        查询账号下所有运行时访问方式资源的标签列表。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for ListAllCoreRuntimeEndpointTags
        :type request: :class:`huaweicloudsdkagentarts.v1.ListAllCoreRuntimeEndpointTagsRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.ListAllCoreRuntimeEndpointTagsResponse`
        """
        http_info = self._list_all_core_runtime_endpoint_tags_http_info(request)
        return self._call_api(**http_info)

    def list_all_core_runtime_endpoint_tags_invoker(self, request):
        http_info = self._list_all_core_runtime_endpoint_tags_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _list_all_core_runtime_endpoint_tags_http_info(cls, request):
        http_info = {
            "method": "GET",
            "resource_path": "/v1/runtime-endpoints/tags",
            "request_type": request.__class__.__name__,
            "response_type": "ListAllCoreRuntimeEndpointTagsResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}

        query_params = []
        if 'offset' in local_var_params:
            query_params.append(('offset', local_var_params['offset']))
        if 'limit' in local_var_params:
            query_params.append(('limit', local_var_params['limit']))

        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def list_all_core_runtime_tags(self, request):
        r"""查询账号下所有Runtime标签列表

        该接口用于查询本账号下所有运行时资源的标签列表。
        **适用场景：**
        查询账号下所有运行时资源的标签列表。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for ListAllCoreRuntimeTags
        :type request: :class:`huaweicloudsdkagentarts.v1.ListAllCoreRuntimeTagsRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.ListAllCoreRuntimeTagsResponse`
        """
        http_info = self._list_all_core_runtime_tags_http_info(request)
        return self._call_api(**http_info)

    def list_all_core_runtime_tags_invoker(self, request):
        http_info = self._list_all_core_runtime_tags_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _list_all_core_runtime_tags_http_info(cls, request):
        http_info = {
            "method": "GET",
            "resource_path": "/v1/runtimes/tags",
            "request_type": request.__class__.__name__,
            "response_type": "ListAllCoreRuntimeTagsResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}

        query_params = []
        if 'offset' in local_var_params:
            query_params.append(('offset', local_var_params['offset']))
        if 'limit' in local_var_params:
            query_params.append(('limit', local_var_params['limit']))

        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def list_all_core_space_tags(self, request):
        r"""查询账号下所有记忆库标签列表

        该接口用于查询本账号下所有记忆库资源的标签列表。
        **适用场景：**
        查询账号下所有记忆库资源的标签列表。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for ListAllCoreSpaceTags
        :type request: :class:`huaweicloudsdkagentarts.v1.ListAllCoreSpaceTagsRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.ListAllCoreSpaceTagsResponse`
        """
        http_info = self._list_all_core_space_tags_http_info(request)
        return self._call_api(**http_info)

    def list_all_core_space_tags_invoker(self, request):
        http_info = self._list_all_core_space_tags_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _list_all_core_space_tags_http_info(cls, request):
        http_info = {
            "method": "GET",
            "resource_path": "/v1/memory-space/tags",
            "request_type": request.__class__.__name__,
            "response_type": "ListAllCoreSpaceTagsResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}

        query_params = []
        if 'offset' in local_var_params:
            query_params.append(('offset', local_var_params['offset']))
        if 'limit' in local_var_params:
            query_params.append(('limit', local_var_params['limit']))

        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def list_all_custom_model_provider_tags(self, request):
        r"""查询账号下所有模型提供商标签列表

        查询账号下所有模型提供商标签列表。**适用场景：** 查询账号下所有模型提供商资源的标签列表。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for ListAllCustomModelProviderTags
        :type request: :class:`huaweicloudsdkagentarts.v1.ListAllCustomModelProviderTagsRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.ListAllCustomModelProviderTagsResponse`
        """
        http_info = self._list_all_custom_model_provider_tags_http_info(request)
        return self._call_api(**http_info)

    def list_all_custom_model_provider_tags_invoker(self, request):
        http_info = self._list_all_custom_model_provider_tags_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _list_all_custom_model_provider_tags_http_info(cls, request):
        http_info = {
            "method": "GET",
            "resource_path": "/v1/custom-model-providers/tags",
            "request_type": request.__class__.__name__,
            "response_type": "ListAllCustomModelProviderTagsResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}

        query_params = []
        if 'offset' in local_var_params:
            query_params.append(('offset', local_var_params['offset']))
        if 'limit' in local_var_params:
            query_params.append(('limit', local_var_params['limit']))

        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def list_core_agent_versions(self, request):
        r"""查询智能体版本列表

        查询指定智能体的所有历史版本记录，按版本号倒序排列。每次更新智能体时自动保存版本快照。
        **适用场景：**
        查看某个智能体的完整变更历史。
        追溯某个时间点的智能体配置状态。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for ListCoreAgentVersions
        :type request: :class:`huaweicloudsdkagentarts.v1.ListCoreAgentVersionsRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.ListCoreAgentVersionsResponse`
        """
        http_info = self._list_core_agent_versions_http_info(request)
        return self._call_api(**http_info)

    def list_core_agent_versions_invoker(self, request):
        http_info = self._list_core_agent_versions_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _list_core_agent_versions_http_info(cls, request):
        http_info = {
            "method": "GET",
            "resource_path": "/v1/core/agents/{agent_id}/versions",
            "request_type": request.__class__.__name__,
            "response_type": "ListCoreAgentVersionsResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'agent_id' in local_var_params:
            path_params['agent_id'] = local_var_params['agent_id']

        query_params = []
        if 'limit' in local_var_params:
            query_params.append(('limit', local_var_params['limit']))
        if 'offset' in local_var_params:
            query_params.append(('offset', local_var_params['offset']))
        if 'sort' in local_var_params:
            query_params.append(('sort', local_var_params['sort']))

        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def list_core_agents(self, request):
        r"""查询智能体列表

        查询当前租户下的智能体列表，支持分页和过滤。
        **适用场景：**
        查看租户下所有智能体实例。
        按名称筛选智能体。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for ListCoreAgents
        :type request: :class:`huaweicloudsdkagentarts.v1.ListCoreAgentsRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.ListCoreAgentsResponse`
        """
        http_info = self._list_core_agents_http_info(request)
        return self._call_api(**http_info)

    def list_core_agents_invoker(self, request):
        http_info = self._list_core_agents_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _list_core_agents_http_info(cls, request):
        http_info = {
            "method": "GET",
            "resource_path": "/v1/core/agents",
            "request_type": request.__class__.__name__,
            "response_type": "ListCoreAgentsResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}

        query_params = []
        if 'name' in local_var_params:
            query_params.append(('name', local_var_params['name']))
        if 'description' in local_var_params:
            query_params.append(('description', local_var_params['description']))
        if 'tag_key_exists' in local_var_params:
            query_params.append(('tag_key_exists', local_var_params['tag_key_exists']))
            collection_formats['tag_key_exists'] = 'multi'
        if 'tag_key_matches' in local_var_params:
            query_params.append(('tag_key_matches', local_var_params['tag_key_matches']))
            collection_formats['tag_key_matches'] = 'multi'
        if 'tag_value_matches' in local_var_params:
            query_params.append(('tag_value_matches', local_var_params['tag_value_matches']))
            collection_formats['tag_value_matches'] = 'multi'
        if 'tag_match_policy' in local_var_params:
            query_params.append(('tag_match_policy', local_var_params['tag_match_policy']))
        if 'match_type' in local_var_params:
            query_params.append(('match_type', local_var_params['match_type']))
        if 'limit' in local_var_params:
            query_params.append(('limit', local_var_params['limit']))
        if 'offset' in local_var_params:
            query_params.append(('offset', local_var_params['offset']))

        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def list_core_browser_profile_tags(self, request):
        r"""查询浏览器配置标签列表

        该API用于查询浏览器配置标签列表。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for ListCoreBrowserProfileTags
        :type request: :class:`huaweicloudsdkagentarts.v1.ListCoreBrowserProfileTagsRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.ListCoreBrowserProfileTagsResponse`
        """
        http_info = self._list_core_browser_profile_tags_http_info(request)
        return self._call_api(**http_info)

    def list_core_browser_profile_tags_invoker(self, request):
        http_info = self._list_core_browser_profile_tags_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _list_core_browser_profile_tags_http_info(cls, request):
        http_info = {
            "method": "GET",
            "resource_path": "/v1/browser-profiles/{profile_id}/tags",
            "request_type": request.__class__.__name__,
            "response_type": "ListCoreBrowserProfileTagsResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'profile_id' in local_var_params:
            path_params['profile_id'] = local_var_params['profile_id']

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def list_core_browser_profiles(self, request):
        r"""查询浏览器配置列表

        该API用于查询浏览器配置列表。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for ListCoreBrowserProfiles
        :type request: :class:`huaweicloudsdkagentarts.v1.ListCoreBrowserProfilesRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.ListCoreBrowserProfilesResponse`
        """
        http_info = self._list_core_browser_profiles_http_info(request)
        return self._call_api(**http_info)

    def list_core_browser_profiles_invoker(self, request):
        http_info = self._list_core_browser_profiles_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _list_core_browser_profiles_http_info(cls, request):
        http_info = {
            "method": "GET",
            "resource_path": "/v1/core/browser-profiles",
            "request_type": request.__class__.__name__,
            "response_type": "ListCoreBrowserProfilesResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}

        query_params = []
        if 'name' in local_var_params:
            query_params.append(('name', local_var_params['name']))
        if 'offset' in local_var_params:
            query_params.append(('offset', local_var_params['offset']))
        if 'limit' in local_var_params:
            query_params.append(('limit', local_var_params['limit']))
        if 'sort_key' in local_var_params:
            query_params.append(('sort_key', local_var_params['sort_key']))
        if 'sort_dir' in local_var_params:
            query_params.append(('sort_dir', local_var_params['sort_dir']))
        if 'tag_key_exists' in local_var_params:
            query_params.append(('tag_key_exists', local_var_params['tag_key_exists']))
            collection_formats['tag_key_exists'] = 'multi'
        if 'tag_key_matches' in local_var_params:
            query_params.append(('tag_key_matches', local_var_params['tag_key_matches']))
            collection_formats['tag_key_matches'] = 'multi'
        if 'tag_value_matches' in local_var_params:
            query_params.append(('tag_value_matches', local_var_params['tag_value_matches']))
            collection_formats['tag_value_matches'] = 'multi'
        if 'tag_match_policy' in local_var_params:
            query_params.append(('tag_match_policy', local_var_params['tag_match_policy']))

        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def list_core_browser_profiles_by_tags(self, request):
        r"""根据标签查询浏览器配置列表

        该API用于根据标签查询浏览器配置列表。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for ListCoreBrowserProfilesByTags
        :type request: :class:`huaweicloudsdkagentarts.v1.ListCoreBrowserProfilesByTagsRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.ListCoreBrowserProfilesByTagsResponse`
        """
        http_info = self._list_core_browser_profiles_by_tags_http_info(request)
        return self._call_api(**http_info)

    def list_core_browser_profiles_by_tags_invoker(self, request):
        http_info = self._list_core_browser_profiles_by_tags_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _list_core_browser_profiles_by_tags_http_info(cls, request):
        http_info = {
            "method": "POST",
            "resource_path": "/v1/browser-profiles/resource-instances/filter",
            "request_type": request.__class__.__name__,
            "response_type": "ListCoreBrowserProfilesByTagsResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}

        query_params = []
        if 'offset' in local_var_params:
            query_params.append(('offset', local_var_params['offset']))
        if 'limit' in local_var_params:
            query_params.append(('limit', local_var_params['limit']))

        header_params = {}

        form_params = {}

        body = None
        if 'body' in local_var_params:
            body = local_var_params['body']
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def list_core_browser_sessions(self, request):
        r"""查询浏览器会话列表

        该API用于查询浏览器会话列表。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for ListCoreBrowserSessions
        :type request: :class:`huaweicloudsdkagentarts.v1.ListCoreBrowserSessionsRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.ListCoreBrowserSessionsResponse`
        """
        http_info = self._list_core_browser_sessions_http_info(request)
        return self._call_api(**http_info)

    def list_core_browser_sessions_invoker(self, request):
        http_info = self._list_core_browser_sessions_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _list_core_browser_sessions_http_info(cls, request):
        http_info = {
            "method": "GET",
            "resource_path": "/v1/core/browser/{browser_id}/sessions",
            "request_type": request.__class__.__name__,
            "response_type": "ListCoreBrowserSessionsResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'browser_id' in local_var_params:
            path_params['browser_id'] = local_var_params['browser_id']

        query_params = []
        if 'limit' in local_var_params:
            query_params.append(('limit', local_var_params['limit']))
        if 'offset' in local_var_params:
            query_params.append(('offset', local_var_params['offset']))
        if 'sort_key' in local_var_params:
            query_params.append(('sort_key', local_var_params['sort_key']))
        if 'sort_dir' in local_var_params:
            query_params.append(('sort_dir', local_var_params['sort_dir']))
        if 'session_id' in local_var_params:
            query_params.append(('session_id', local_var_params['session_id']))
        if 'status' in local_var_params:
            query_params.append(('status', local_var_params['status']))
        if 'session_name' in local_var_params:
            query_params.append(('session_name', local_var_params['session_name']))

        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def list_core_browser_tags(self, request):
        r"""查询浏览器标签列表

        该API用于查询浏览器标签列表。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for ListCoreBrowserTags
        :type request: :class:`huaweicloudsdkagentarts.v1.ListCoreBrowserTagsRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.ListCoreBrowserTagsResponse`
        """
        http_info = self._list_core_browser_tags_http_info(request)
        return self._call_api(**http_info)

    def list_core_browser_tags_invoker(self, request):
        http_info = self._list_core_browser_tags_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _list_core_browser_tags_http_info(cls, request):
        http_info = {
            "method": "GET",
            "resource_path": "/v1/browsers/{browser_id}/tags",
            "request_type": request.__class__.__name__,
            "response_type": "ListCoreBrowserTagsResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'browser_id' in local_var_params:
            path_params['browser_id'] = local_var_params['browser_id']

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def list_core_browsers(self, request):
        r"""查询浏览器列表

        该API用于查询浏览器列表。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for ListCoreBrowsers
        :type request: :class:`huaweicloudsdkagentarts.v1.ListCoreBrowsersRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.ListCoreBrowsersResponse`
        """
        http_info = self._list_core_browsers_http_info(request)
        return self._call_api(**http_info)

    def list_core_browsers_invoker(self, request):
        http_info = self._list_core_browsers_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _list_core_browsers_http_info(cls, request):
        http_info = {
            "method": "GET",
            "resource_path": "/v1/core/browsers",
            "request_type": request.__class__.__name__,
            "response_type": "ListCoreBrowsersResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}

        query_params = []
        if 'name' in local_var_params:
            query_params.append(('name', local_var_params['name']))
        if 'offset' in local_var_params:
            query_params.append(('offset', local_var_params['offset']))
        if 'limit' in local_var_params:
            query_params.append(('limit', local_var_params['limit']))
        if 'sort_key' in local_var_params:
            query_params.append(('sort_key', local_var_params['sort_key']))
        if 'sort_dir' in local_var_params:
            query_params.append(('sort_dir', local_var_params['sort_dir']))
        if 'tag_key_exists' in local_var_params:
            query_params.append(('tag_key_exists', local_var_params['tag_key_exists']))
            collection_formats['tag_key_exists'] = 'multi'
        if 'tag_key_matches' in local_var_params:
            query_params.append(('tag_key_matches', local_var_params['tag_key_matches']))
            collection_formats['tag_key_matches'] = 'multi'
        if 'tag_value_matches' in local_var_params:
            query_params.append(('tag_value_matches', local_var_params['tag_value_matches']))
            collection_formats['tag_value_matches'] = 'multi'
        if 'tag_match_policy' in local_var_params:
            query_params.append(('tag_match_policy', local_var_params['tag_match_policy']))

        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def list_core_browsers_by_tags(self, request):
        r"""根据标签查询浏览器列表

        该API用于根据标签查询浏览器列表。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for ListCoreBrowsersByTags
        :type request: :class:`huaweicloudsdkagentarts.v1.ListCoreBrowsersByTagsRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.ListCoreBrowsersByTagsResponse`
        """
        http_info = self._list_core_browsers_by_tags_http_info(request)
        return self._call_api(**http_info)

    def list_core_browsers_by_tags_invoker(self, request):
        http_info = self._list_core_browsers_by_tags_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _list_core_browsers_by_tags_http_info(cls, request):
        http_info = {
            "method": "POST",
            "resource_path": "/v1/browsers/resource-instances/filter",
            "request_type": request.__class__.__name__,
            "response_type": "ListCoreBrowsersByTagsResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}

        query_params = []
        if 'offset' in local_var_params:
            query_params.append(('offset', local_var_params['offset']))
        if 'limit' in local_var_params:
            query_params.append(('limit', local_var_params['limit']))

        header_params = {}

        form_params = {}

        body = None
        if 'body' in local_var_params:
            body = local_var_params['body']
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def list_core_code_interpreter_tags(self, request):
        r"""查询代码解释器标签列表

        该API用于查询代码解释器标签列表。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for ListCoreCodeInterpreterTags
        :type request: :class:`huaweicloudsdkagentarts.v1.ListCoreCodeInterpreterTagsRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.ListCoreCodeInterpreterTagsResponse`
        """
        http_info = self._list_core_code_interpreter_tags_http_info(request)
        return self._call_api(**http_info)

    def list_core_code_interpreter_tags_invoker(self, request):
        http_info = self._list_core_code_interpreter_tags_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _list_core_code_interpreter_tags_http_info(cls, request):
        http_info = {
            "method": "GET",
            "resource_path": "/v1/code-interpreters/{code_interpreter_id}/tags",
            "request_type": request.__class__.__name__,
            "response_type": "ListCoreCodeInterpreterTagsResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'code_interpreter_id' in local_var_params:
            path_params['code_interpreter_id'] = local_var_params['code_interpreter_id']

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def list_core_code_interpreters(self, request):
        r"""查询代码解释器列表

        该API用于查询代码解释器列表。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for ListCoreCodeInterpreters
        :type request: :class:`huaweicloudsdkagentarts.v1.ListCoreCodeInterpretersRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.ListCoreCodeInterpretersResponse`
        """
        http_info = self._list_core_code_interpreters_http_info(request)
        return self._call_api(**http_info)

    def list_core_code_interpreters_invoker(self, request):
        http_info = self._list_core_code_interpreters_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _list_core_code_interpreters_http_info(cls, request):
        http_info = {
            "method": "GET",
            "resource_path": "/v1/core/code-interpreters",
            "request_type": request.__class__.__name__,
            "response_type": "ListCoreCodeInterpretersResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}

        query_params = []
        if 'name' in local_var_params:
            query_params.append(('name', local_var_params['name']))
        if 'offset' in local_var_params:
            query_params.append(('offset', local_var_params['offset']))
        if 'limit' in local_var_params:
            query_params.append(('limit', local_var_params['limit']))
        if 'sort_key' in local_var_params:
            query_params.append(('sort_key', local_var_params['sort_key']))
        if 'sort_dir' in local_var_params:
            query_params.append(('sort_dir', local_var_params['sort_dir']))
        if 'tag_key_exists' in local_var_params:
            query_params.append(('tag_key_exists', local_var_params['tag_key_exists']))
            collection_formats['tag_key_exists'] = 'multi'
        if 'tag_key_matches' in local_var_params:
            query_params.append(('tag_key_matches', local_var_params['tag_key_matches']))
            collection_formats['tag_key_matches'] = 'multi'
        if 'tag_value_matches' in local_var_params:
            query_params.append(('tag_value_matches', local_var_params['tag_value_matches']))
            collection_formats['tag_value_matches'] = 'multi'
        if 'tag_match_policy' in local_var_params:
            query_params.append(('tag_match_policy', local_var_params['tag_match_policy']))

        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def list_core_code_interpreters_by_tags(self, request):
        r"""根据标签查询代码解释器列表

        该API用于根据标签查询代码解释器列表。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for ListCoreCodeInterpretersByTags
        :type request: :class:`huaweicloudsdkagentarts.v1.ListCoreCodeInterpretersByTagsRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.ListCoreCodeInterpretersByTagsResponse`
        """
        http_info = self._list_core_code_interpreters_by_tags_http_info(request)
        return self._call_api(**http_info)

    def list_core_code_interpreters_by_tags_invoker(self, request):
        http_info = self._list_core_code_interpreters_by_tags_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _list_core_code_interpreters_by_tags_http_info(cls, request):
        http_info = {
            "method": "POST",
            "resource_path": "/v1/code-interpreters/resource-instances/filter",
            "request_type": request.__class__.__name__,
            "response_type": "ListCoreCodeInterpretersByTagsResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}

        query_params = []
        if 'offset' in local_var_params:
            query_params.append(('offset', local_var_params['offset']))
        if 'limit' in local_var_params:
            query_params.append(('limit', local_var_params['limit']))

        header_params = {}

        form_params = {}

        body = None
        if 'body' in local_var_params:
            body = local_var_params['body']
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def list_core_environment_by_tags(self, request):
        r"""查询Environment资源实例列表

        该接口用于根据标签过滤条件查询运行环境的资源列表。
        **适用场景：**
        根据标签条件查找对应的运行环境资源。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for ListCoreEnvironmentByTags
        :type request: :class:`huaweicloudsdkagentarts.v1.ListCoreEnvironmentByTagsRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.ListCoreEnvironmentByTagsResponse`
        """
        http_info = self._list_core_environment_by_tags_http_info(request)
        return self._call_api(**http_info)

    def list_core_environment_by_tags_invoker(self, request):
        http_info = self._list_core_environment_by_tags_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _list_core_environment_by_tags_http_info(cls, request):
        http_info = {
            "method": "POST",
            "resource_path": "/v1/environments/resource-instances/filter",
            "request_type": request.__class__.__name__,
            "response_type": "ListCoreEnvironmentByTagsResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}

        query_params = []
        if 'offset' in local_var_params:
            query_params.append(('offset', local_var_params['offset']))
        if 'limit' in local_var_params:
            query_params.append(('limit', local_var_params['limit']))

        header_params = {}

        form_params = {}

        body = None
        if 'body' in local_var_params:
            body = local_var_params['body']
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def list_core_environment_tags(self, request):
        r"""查询Environment标签列表

        该接口用于查询运行环境的资源标签。
        **适用场景：**
        查询运行环境的资源标签。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for ListCoreEnvironmentTags
        :type request: :class:`huaweicloudsdkagentarts.v1.ListCoreEnvironmentTagsRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.ListCoreEnvironmentTagsResponse`
        """
        http_info = self._list_core_environment_tags_http_info(request)
        return self._call_api(**http_info)

    def list_core_environment_tags_invoker(self, request):
        http_info = self._list_core_environment_tags_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _list_core_environment_tags_http_info(cls, request):
        http_info = {
            "method": "GET",
            "resource_path": "/v1/environments/{environment_id}/tags",
            "request_type": request.__class__.__name__,
            "response_type": "ListCoreEnvironmentTagsResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'environment_id' in local_var_params:
            path_params['environment_id'] = local_var_params['environment_id']

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def list_core_environments(self, request):
        r"""查询环境列表

        查询当前租户下的环境列表，支持分页和过滤。
        **适用场景：**
        查看租户下所有环境实例。
        按名称筛选环境。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for ListCoreEnvironments
        :type request: :class:`huaweicloudsdkagentarts.v1.ListCoreEnvironmentsRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.ListCoreEnvironmentsResponse`
        """
        http_info = self._list_core_environments_http_info(request)
        return self._call_api(**http_info)

    def list_core_environments_invoker(self, request):
        http_info = self._list_core_environments_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _list_core_environments_http_info(cls, request):
        http_info = {
            "method": "GET",
            "resource_path": "/v1/core/environments",
            "request_type": request.__class__.__name__,
            "response_type": "ListCoreEnvironmentsResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}

        query_params = []
        if 'name' in local_var_params:
            query_params.append(('name', local_var_params['name']))
        if 'description' in local_var_params:
            query_params.append(('description', local_var_params['description']))
        if 'tag_key_exists' in local_var_params:
            query_params.append(('tag_key_exists', local_var_params['tag_key_exists']))
            collection_formats['tag_key_exists'] = 'multi'
        if 'tag_key_matches' in local_var_params:
            query_params.append(('tag_key_matches', local_var_params['tag_key_matches']))
            collection_formats['tag_key_matches'] = 'multi'
        if 'tag_value_matches' in local_var_params:
            query_params.append(('tag_value_matches', local_var_params['tag_value_matches']))
            collection_formats['tag_value_matches'] = 'multi'
        if 'tag_match_policy' in local_var_params:
            query_params.append(('tag_match_policy', local_var_params['tag_match_policy']))
        if 'match_type' in local_var_params:
            query_params.append(('match_type', local_var_params['match_type']))
        if 'limit' in local_var_params:
            query_params.append(('limit', local_var_params['limit']))
        if 'offset' in local_var_params:
            query_params.append(('offset', local_var_params['offset']))

        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def list_core_gateway_quotas(self, request):
        r"""查询账号配额

        获取当前认证账号的网关相关的有效配额信息，包括配额类型、最小值、最大值、配额值和已使用数量。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for ListCoreGatewayQuotas
        :type request: :class:`huaweicloudsdkagentarts.v1.ListCoreGatewayQuotasRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.ListCoreGatewayQuotasResponse`
        """
        http_info = self._list_core_gateway_quotas_http_info(request)
        return self._call_api(**http_info)

    def list_core_gateway_quotas_invoker(self, request):
        http_info = self._list_core_gateway_quotas_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _list_core_gateway_quotas_http_info(cls, request):
        http_info = {
            "method": "GET",
            "resource_path": "/v1/core/gateway-quotas",
            "request_type": request.__class__.__name__,
            "response_type": "ListCoreGatewayQuotasResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}

        query_params = []
        if 'gateway_id' in local_var_params:
            query_params.append(('gateway_id', local_var_params['gateway_id']))
        if 'limit' in local_var_params:
            query_params.append(('limit', local_var_params['limit']))
        if 'offset' in local_var_params:
            query_params.append(('offset', local_var_params['offset']))

        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def list_core_gateway_supported_features(self, request):
        r"""查询网关支持特性列表

        查询网关支持特性列表。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for ListCoreGatewaySupportedFeatures
        :type request: :class:`huaweicloudsdkagentarts.v1.ListCoreGatewaySupportedFeaturesRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.ListCoreGatewaySupportedFeaturesResponse`
        """
        http_info = self._list_core_gateway_supported_features_http_info(request)
        return self._call_api(**http_info)

    def list_core_gateway_supported_features_invoker(self, request):
        http_info = self._list_core_gateway_supported_features_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _list_core_gateway_supported_features_http_info(cls, request):
        http_info = {
            "method": "GET",
            "resource_path": "/v1/core/gateway-supported-features",
            "request_type": request.__class__.__name__,
            "response_type": "ListCoreGatewaySupportedFeaturesResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}

        query_params = []
        if 'gateway_id' in local_var_params:
            query_params.append(('gateway_id', local_var_params['gateway_id']))
        if 'limit' in local_var_params:
            query_params.append(('limit', local_var_params['limit']))
        if 'offset' in local_var_params:
            query_params.append(('offset', local_var_params['offset']))

        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def list_core_gateway_supported_services(self, request):
        r"""查询网关支持服务列表

        当选择云服务Open API类型的target时，获取支持的主力核心服务列表。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for ListCoreGatewaySupportedServices
        :type request: :class:`huaweicloudsdkagentarts.v1.ListCoreGatewaySupportedServicesRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.ListCoreGatewaySupportedServicesResponse`
        """
        http_info = self._list_core_gateway_supported_services_http_info(request)
        return self._call_api(**http_info)

    def list_core_gateway_supported_services_invoker(self, request):
        http_info = self._list_core_gateway_supported_services_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _list_core_gateway_supported_services_http_info(cls, request):
        http_info = {
            "method": "GET",
            "resource_path": "/v1/core/gateway-supported-services",
            "request_type": request.__class__.__name__,
            "response_type": "ListCoreGatewaySupportedServicesResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def list_core_gateway_tags(self, request):
        r"""查询网关标签列表

        查询网关标签列表。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for ListCoreGatewayTags
        :type request: :class:`huaweicloudsdkagentarts.v1.ListCoreGatewayTagsRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.ListCoreGatewayTagsResponse`
        """
        http_info = self._list_core_gateway_tags_http_info(request)
        return self._call_api(**http_info)

    def list_core_gateway_tags_invoker(self, request):
        http_info = self._list_core_gateway_tags_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _list_core_gateway_tags_http_info(cls, request):
        http_info = {
            "method": "GET",
            "resource_path": "/v1/gateways/{gateway_id}/tags",
            "request_type": request.__class__.__name__,
            "response_type": "ListCoreGatewayTagsResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'gateway_id' in local_var_params:
            path_params['gateway_id'] = local_var_params['gateway_id']

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def list_core_gateway_targets(self, request):
        r"""列出目标服务

        列出指定网关的所有目标服务，支持分页功能。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for ListCoreGatewayTargets
        :type request: :class:`huaweicloudsdkagentarts.v1.ListCoreGatewayTargetsRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.ListCoreGatewayTargetsResponse`
        """
        http_info = self._list_core_gateway_targets_http_info(request)
        return self._call_api(**http_info)

    def list_core_gateway_targets_invoker(self, request):
        http_info = self._list_core_gateway_targets_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _list_core_gateway_targets_http_info(cls, request):
        http_info = {
            "method": "GET",
            "resource_path": "/v1/core/gateways/{gateway_id}/targets",
            "request_type": request.__class__.__name__,
            "response_type": "ListCoreGatewayTargetsResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'gateway_id' in local_var_params:
            path_params['gateway_id'] = local_var_params['gateway_id']

        query_params = []
        if 'limit' in local_var_params:
            query_params.append(('limit', local_var_params['limit']))
        if 'offset' in local_var_params:
            query_params.append(('offset', local_var_params['offset']))

        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def list_core_gateways(self, request):
        r"""列出所有网关

        检索所有网关的列表，支持可选的过滤和分页功能。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for ListCoreGateways
        :type request: :class:`huaweicloudsdkagentarts.v1.ListCoreGatewaysRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.ListCoreGatewaysResponse`
        """
        http_info = self._list_core_gateways_http_info(request)
        return self._call_api(**http_info)

    def list_core_gateways_invoker(self, request):
        http_info = self._list_core_gateways_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _list_core_gateways_http_info(cls, request):
        http_info = {
            "method": "GET",
            "resource_path": "/v1/core/gateways",
            "request_type": request.__class__.__name__,
            "response_type": "ListCoreGatewaysResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}

        query_params = []
        if 'name' in local_var_params:
            query_params.append(('name', local_var_params['name']))
        if 'status' in local_var_params:
            query_params.append(('status', local_var_params['status']))
        if 'gateway_id' in local_var_params:
            query_params.append(('gateway_id', local_var_params['gateway_id']))
        if 'tag_key_exists' in local_var_params:
            query_params.append(('tag_key_exists', local_var_params['tag_key_exists']))
            collection_formats['tag_key_exists'] = 'multi'
        if 'policy_engine' in local_var_params:
            query_params.append(('policy_engine', local_var_params['policy_engine']))
        if 'tag_key_matches' in local_var_params:
            query_params.append(('tag_key_matches', local_var_params['tag_key_matches']))
            collection_formats['tag_key_matches'] = 'multi'
        if 'tag_value_matches' in local_var_params:
            query_params.append(('tag_value_matches', local_var_params['tag_value_matches']))
            collection_formats['tag_value_matches'] = 'multi'
        if 'tag_match_policy' in local_var_params:
            query_params.append(('tag_match_policy', local_var_params['tag_match_policy']))
        if 'limit' in local_var_params:
            query_params.append(('limit', local_var_params['limit']))
        if 'offset' in local_var_params:
            query_params.append(('offset', local_var_params['offset']))

        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def list_core_gateways_by_tags(self, request):
        r"""根据标签查询网关列表

        根据标签过滤条件查询网关列表。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for ListCoreGatewaysByTags
        :type request: :class:`huaweicloudsdkagentarts.v1.ListCoreGatewaysByTagsRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.ListCoreGatewaysByTagsResponse`
        """
        http_info = self._list_core_gateways_by_tags_http_info(request)
        return self._call_api(**http_info)

    def list_core_gateways_by_tags_invoker(self, request):
        http_info = self._list_core_gateways_by_tags_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _list_core_gateways_by_tags_http_info(cls, request):
        http_info = {
            "method": "POST",
            "resource_path": "/v1/gateways/resource-instances/filter",
            "request_type": request.__class__.__name__,
            "response_type": "ListCoreGatewaysByTagsResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}

        query_params = []
        if 'offset' in local_var_params:
            query_params.append(('offset', local_var_params['offset']))
        if 'limit' in local_var_params:
            query_params.append(('limit', local_var_params['limit']))

        header_params = {}

        form_params = {}

        body = None
        if 'body' in local_var_params:
            body = local_var_params['body']
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def list_core_ingress_networks(self, request):
        r"""查询VPC入站网络列表

        该接口用于查询某一个具体的Agent网关下的所有入站网络列表，不支持分页。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for ListCoreIngressNetworks
        :type request: :class:`huaweicloudsdkagentarts.v1.ListCoreIngressNetworksRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.ListCoreIngressNetworksResponse`
        """
        http_info = self._list_core_ingress_networks_http_info(request)
        return self._call_api(**http_info)

    def list_core_ingress_networks_invoker(self, request):
        http_info = self._list_core_ingress_networks_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _list_core_ingress_networks_http_info(cls, request):
        http_info = {
            "method": "GET",
            "resource_path": "/v1/core/ingresses/{ingress_id}/vpc-networks",
            "request_type": request.__class__.__name__,
            "response_type": "ListCoreIngressNetworksResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'ingress_id' in local_var_params:
            path_params['ingress_id'] = local_var_params['ingress_id']

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def list_core_ingresses(self, request):
        r"""批量查询网关

        该接口用于查询Ingress列表，支持按名称模糊匹配和分页查询。
        **适用场景：**
        查询租户下的所有Ingress列表。
        根据Ingress名称进行模糊查询。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for ListCoreIngresses
        :type request: :class:`huaweicloudsdkagentarts.v1.ListCoreIngressesRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.ListCoreIngressesResponse`
        """
        http_info = self._list_core_ingresses_http_info(request)
        return self._call_api(**http_info)

    def list_core_ingresses_invoker(self, request):
        http_info = self._list_core_ingresses_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _list_core_ingresses_http_info(cls, request):
        http_info = {
            "method": "GET",
            "resource_path": "/v1/core/ingresses",
            "request_type": request.__class__.__name__,
            "response_type": "ListCoreIngressesResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}

        query_params = []
        if 'name' in local_var_params:
            query_params.append(('name', local_var_params['name']))
        if 'offset' in local_var_params:
            query_params.append(('offset', local_var_params['offset']))
        if 'limit' in local_var_params:
            query_params.append(('limit', local_var_params['limit']))

        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def list_core_knowledge_base_doc_chunks(self, request):
        r"""获取知识库文档切片列表

        获取知识文档的切片列表。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for ListCoreKnowledgeBaseDocChunks
        :type request: :class:`huaweicloudsdkagentarts.v1.ListCoreKnowledgeBaseDocChunksRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.ListCoreKnowledgeBaseDocChunksResponse`
        """
        http_info = self._list_core_knowledge_base_doc_chunks_http_info(request)
        return self._call_api(**http_info)

    def list_core_knowledge_base_doc_chunks_invoker(self, request):
        http_info = self._list_core_knowledge_base_doc_chunks_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _list_core_knowledge_base_doc_chunks_http_info(cls, request):
        http_info = {
            "method": "GET",
            "resource_path": "/v1/core/knowledge-bases/{knowledge_base_id}/chunks",
            "request_type": request.__class__.__name__,
            "response_type": "ListCoreKnowledgeBaseDocChunksResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'knowledge_base_id' in local_var_params:
            path_params['knowledge_base_id'] = local_var_params['knowledge_base_id']

        query_params = []
        if 'doc_id' in local_var_params:
            query_params.append(('doc_id', local_var_params['doc_id']))

        if 'chunk_text' in local_var_params:
            query_params.append(('chunk_text', local_var_params['chunk_text']))

        if 'chunk_title' in local_var_params:
            query_params.append(('chunk_title', local_var_params['chunk_title']))

        if 'chunk_id' in local_var_params:
            query_params.append(('chunk_id', local_var_params['chunk_id']))

        if 'offset' in local_var_params:
            query_params.append(('offset', local_var_params['offset']))

        if 'limit' in local_var_params:
            query_params.append(('limit', local_var_params['limit']))

        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = []

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def list_core_knowledge_base_docs(self, request):
        r"""获取知识库文档列表

        获取知识库文档列表。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for ListCoreKnowledgeBaseDocs
        :type request: :class:`huaweicloudsdkagentarts.v1.ListCoreKnowledgeBaseDocsRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.ListCoreKnowledgeBaseDocsResponse`
        """
        http_info = self._list_core_knowledge_base_docs_http_info(request)
        return self._call_api(**http_info)

    def list_core_knowledge_base_docs_invoker(self, request):
        http_info = self._list_core_knowledge_base_docs_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _list_core_knowledge_base_docs_http_info(cls, request):
        http_info = {
            "method": "GET",
            "resource_path": "/v1/core/knowledge-bases/{knowledge_base_id}/docs",
            "request_type": request.__class__.__name__,
            "response_type": "ListCoreKnowledgeBaseDocsResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'knowledge_base_id' in local_var_params:
            path_params['knowledge_base_id'] = local_var_params['knowledge_base_id']

        query_params = []
        if 'id' in local_var_params:
            query_params.append(('id', local_var_params['id']))

        if 'name' in local_var_params:
            query_params.append(('name', local_var_params['name']))

        if 'doc_type' in local_var_params:
            query_params.append(('doc_type', local_var_params['doc_type']))

        if 'status' in local_var_params:
            query_params.append(('status', local_var_params['status']))

        if 'offset' in local_var_params:
            query_params.append(('offset', local_var_params['offset']))

        if 'limit' in local_var_params:
            query_params.append(('limit', local_var_params['limit']))

        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = []

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def list_core_knowledge_bases(self, request):
        r"""获取知识库列表

        查询知识库列表。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for ListCoreKnowledgeBases
        :type request: :class:`huaweicloudsdkagentarts.v1.ListCoreKnowledgeBasesRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.ListCoreKnowledgeBasesResponse`
        """
        http_info = self._list_core_knowledge_bases_http_info(request)
        return self._call_api(**http_info)

    def list_core_knowledge_bases_invoker(self, request):
        http_info = self._list_core_knowledge_bases_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _list_core_knowledge_bases_http_info(cls, request):
        http_info = {
            "method": "GET",
            "resource_path": "/v1/core/knowledge-bases",
            "request_type": request.__class__.__name__,
            "response_type": "ListCoreKnowledgeBasesResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        query_params = []
        if 'id' in local_var_params:
            query_params.append(('id', local_var_params['id']))

        if 'name' in local_var_params:
            query_params.append(('name', local_var_params['name']))

        if 'status' in local_var_params:
            query_params.append(('status', local_var_params['status']))

        if 'offset' in local_var_params:
            query_params.append(('offset', local_var_params['offset']))

        if 'limit' in local_var_params:
            query_params.append(('limit', local_var_params['limit']))

        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = []

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def list_core_managed_agent_by_tags(self, request):
        r"""查询ManagedAgent资源实例列表

        该接口用于根据标签过滤条件查询托管智能体的资源列表。
        **适用场景：**
        根据标签条件查找对应的托管智能体资源。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for ListCoreManagedAgentByTags
        :type request: :class:`huaweicloudsdkagentarts.v1.ListCoreManagedAgentByTagsRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.ListCoreManagedAgentByTagsResponse`
        """
        http_info = self._list_core_managed_agent_by_tags_http_info(request)
        return self._call_api(**http_info)

    def list_core_managed_agent_by_tags_invoker(self, request):
        http_info = self._list_core_managed_agent_by_tags_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _list_core_managed_agent_by_tags_http_info(cls, request):
        http_info = {
            "method": "POST",
            "resource_path": "/v1/managed-agents/resource-instances/filter",
            "request_type": request.__class__.__name__,
            "response_type": "ListCoreManagedAgentByTagsResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}

        query_params = []
        if 'offset' in local_var_params:
            query_params.append(('offset', local_var_params['offset']))
        if 'limit' in local_var_params:
            query_params.append(('limit', local_var_params['limit']))

        header_params = {}

        form_params = {}

        body = None
        if 'body' in local_var_params:
            body = local_var_params['body']
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def list_core_managed_agent_tags(self, request):
        r"""查询ManagedAgent标签列表

        该接口用于查询托管智能体的资源标签。
        **适用场景：**
        查询托管智能体的资源标签。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for ListCoreManagedAgentTags
        :type request: :class:`huaweicloudsdkagentarts.v1.ListCoreManagedAgentTagsRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.ListCoreManagedAgentTagsResponse`
        """
        http_info = self._list_core_managed_agent_tags_http_info(request)
        return self._call_api(**http_info)

    def list_core_managed_agent_tags_invoker(self, request):
        http_info = self._list_core_managed_agent_tags_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _list_core_managed_agent_tags_http_info(cls, request):
        http_info = {
            "method": "GET",
            "resource_path": "/v1/managed-agents/{agent_id}/tags",
            "request_type": request.__class__.__name__,
            "response_type": "ListCoreManagedAgentTagsResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'agent_id' in local_var_params:
            path_params['agent_id'] = local_var_params['agent_id']

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def list_core_runtime_by_tags(self, request):
        r"""根据标签查询Runtime资源实例列表

        该接口用于根据标签过滤条件查询智能体运行时的资源列表。
        **适用场景：**
        根据标签条件查找对应的智能体运行时资源。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for ListCoreRuntimeByTags
        :type request: :class:`huaweicloudsdkagentarts.v1.ListCoreRuntimeByTagsRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.ListCoreRuntimeByTagsResponse`
        """
        http_info = self._list_core_runtime_by_tags_http_info(request)
        return self._call_api(**http_info)

    def list_core_runtime_by_tags_invoker(self, request):
        http_info = self._list_core_runtime_by_tags_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _list_core_runtime_by_tags_http_info(cls, request):
        http_info = {
            "method": "POST",
            "resource_path": "/v1/runtimes/resource-instances/filter",
            "request_type": request.__class__.__name__,
            "response_type": "ListCoreRuntimeByTagsResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}

        query_params = []
        if 'offset' in local_var_params:
            query_params.append(('offset', local_var_params['offset']))
        if 'limit' in local_var_params:
            query_params.append(('limit', local_var_params['limit']))

        header_params = {}

        form_params = {}

        body = None
        if 'body' in local_var_params:
            body = local_var_params['body']
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def list_core_runtime_endpoint_by_tags(self, request):
        r"""查询RuntimeEndpoint资源实例列表

        该接口用于根据标签过滤条件查询智能体运行时访问方式的资源列表。
        **适用场景：**
        根据标签条件查找对应的智能体运行时访问方式资源。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for ListCoreRuntimeEndpointByTags
        :type request: :class:`huaweicloudsdkagentarts.v1.ListCoreRuntimeEndpointByTagsRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.ListCoreRuntimeEndpointByTagsResponse`
        """
        http_info = self._list_core_runtime_endpoint_by_tags_http_info(request)
        return self._call_api(**http_info)

    def list_core_runtime_endpoint_by_tags_invoker(self, request):
        http_info = self._list_core_runtime_endpoint_by_tags_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _list_core_runtime_endpoint_by_tags_http_info(cls, request):
        http_info = {
            "method": "POST",
            "resource_path": "/v1/runtime-endpoints/resource-instances/filter",
            "request_type": request.__class__.__name__,
            "response_type": "ListCoreRuntimeEndpointByTagsResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}

        query_params = []
        if 'offset' in local_var_params:
            query_params.append(('offset', local_var_params['offset']))
        if 'limit' in local_var_params:
            query_params.append(('limit', local_var_params['limit']))

        header_params = {}

        form_params = {}

        body = None
        if 'body' in local_var_params:
            body = local_var_params['body']
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def list_core_runtime_endpoint_tags(self, request):
        r"""查询RuntimeEndpoint标签列表

        该接口用于查询运行时访问方式的资源标签。
        **适用场景：**
        查询运行时访问方式的资源标签。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for ListCoreRuntimeEndpointTags
        :type request: :class:`huaweicloudsdkagentarts.v1.ListCoreRuntimeEndpointTagsRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.ListCoreRuntimeEndpointTagsResponse`
        """
        http_info = self._list_core_runtime_endpoint_tags_http_info(request)
        return self._call_api(**http_info)

    def list_core_runtime_endpoint_tags_invoker(self, request):
        http_info = self._list_core_runtime_endpoint_tags_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _list_core_runtime_endpoint_tags_http_info(cls, request):
        http_info = {
            "method": "GET",
            "resource_path": "/v1/runtime-endpoints/{endpoint_id}/tags",
            "request_type": request.__class__.__name__,
            "response_type": "ListCoreRuntimeEndpointTagsResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'endpoint_id' in local_var_params:
            path_params['endpoint_id'] = local_var_params['endpoint_id']

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def list_core_runtime_endpoints(self, request):
        r"""批量查询runtime访问方式

        该接口用于根据运行时ID查询某一个具体的Agent运行时下的访问方式列表。支持分页查询。
        **适用场景：**
        根据Agent运行时ID查询该运行时的访问方式列表。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for ListCoreRuntimeEndpoints
        :type request: :class:`huaweicloudsdkagentarts.v1.ListCoreRuntimeEndpointsRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.ListCoreRuntimeEndpointsResponse`
        """
        http_info = self._list_core_runtime_endpoints_http_info(request)
        return self._call_api(**http_info)

    def list_core_runtime_endpoints_invoker(self, request):
        http_info = self._list_core_runtime_endpoints_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _list_core_runtime_endpoints_http_info(cls, request):
        http_info = {
            "method": "GET",
            "resource_path": "/v1/core/runtimes/{runtime_id}/endpoints",
            "request_type": request.__class__.__name__,
            "response_type": "ListCoreRuntimeEndpointsResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'runtime_id' in local_var_params:
            path_params['runtime_id'] = local_var_params['runtime_id']

        query_params = []
        if 'offset' in local_var_params:
            query_params.append(('offset', local_var_params['offset']))
        if 'limit' in local_var_params:
            query_params.append(('limit', local_var_params['limit']))
        if 'tag_key_exists' in local_var_params:
            query_params.append(('tag_key_exists', local_var_params['tag_key_exists']))
        if 'tag_key_matches' in local_var_params:
            query_params.append(('tag_key_matches', local_var_params['tag_key_matches']))
        if 'tag_value_matches' in local_var_params:
            query_params.append(('tag_value_matches', local_var_params['tag_value_matches']))
        if 'tag_match_policy' in local_var_params:
            query_params.append(('tag_match_policy', local_var_params['tag_match_policy']))

        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def list_core_runtime_specs(self, request):
        r"""查询当前可用的运行时规格

        该接口用于查询当前租户可用的智能体运行时CPU和内存规格组合列表。租户默认只能配置2U8G规格，如果需要配置其他规格，请提交工单申请。
        **适用场景：**
        创建或更新运行时前，查询可用的资源规格组合。
        **接口约束：**
        默认只返回2U8G规格，其他规格需要通过工单申请加入白名单后才会返回。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for ListCoreRuntimeSpecs
        :type request: :class:`huaweicloudsdkagentarts.v1.ListCoreRuntimeSpecsRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.ListCoreRuntimeSpecsResponse`
        """
        http_info = self._list_core_runtime_specs_http_info(request)
        return self._call_api(**http_info)

    def list_core_runtime_specs_invoker(self, request):
        http_info = self._list_core_runtime_specs_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _list_core_runtime_specs_http_info(cls, request):
        http_info = {
            "method": "GET",
            "resource_path": "/v1/core/runtime-specs",
            "request_type": request.__class__.__name__,
            "response_type": "ListCoreRuntimeSpecsResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}

        query_params = []
        if 'offset' in local_var_params:
            query_params.append(('offset', local_var_params['offset']))
        if 'limit' in local_var_params:
            query_params.append(('limit', local_var_params['limit']))

        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def list_core_runtime_tags(self, request):
        r"""查询Runtime标签列表

        该接口用于查询运行时的资源标签。
        **适用场景：**
        查询运行时的资源标签。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for ListCoreRuntimeTags
        :type request: :class:`huaweicloudsdkagentarts.v1.ListCoreRuntimeTagsRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.ListCoreRuntimeTagsResponse`
        """
        http_info = self._list_core_runtime_tags_http_info(request)
        return self._call_api(**http_info)

    def list_core_runtime_tags_invoker(self, request):
        http_info = self._list_core_runtime_tags_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _list_core_runtime_tags_http_info(cls, request):
        http_info = {
            "method": "GET",
            "resource_path": "/v1/runtimes/{runtime_id}/tags",
            "request_type": request.__class__.__name__,
            "response_type": "ListCoreRuntimeTagsResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'runtime_id' in local_var_params:
            path_params['runtime_id'] = local_var_params['runtime_id']

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def list_core_runtime_versions(self, request):
        r"""批量查询版本

        该接口用于根据运行时ID查询某一个具体的Agent运行时下的版本列表。支持分页查询。
        **适用场景：**
        根据Agent运行时ID查询该运行时的版本列表。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for ListCoreRuntimeVersions
        :type request: :class:`huaweicloudsdkagentarts.v1.ListCoreRuntimeVersionsRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.ListCoreRuntimeVersionsResponse`
        """
        http_info = self._list_core_runtime_versions_http_info(request)
        return self._call_api(**http_info)

    def list_core_runtime_versions_invoker(self, request):
        http_info = self._list_core_runtime_versions_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _list_core_runtime_versions_http_info(cls, request):
        http_info = {
            "method": "GET",
            "resource_path": "/v1/core/runtimes/{runtime_id}/versions",
            "request_type": request.__class__.__name__,
            "response_type": "ListCoreRuntimeVersionsResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'runtime_id' in local_var_params:
            path_params['runtime_id'] = local_var_params['runtime_id']

        query_params = []
        if 'offset' in local_var_params:
            query_params.append(('offset', local_var_params['offset']))
        if 'limit' in local_var_params:
            query_params.append(('limit', local_var_params['limit']))

        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def list_core_runtimes(self, request):
        r"""批量查询runtime

        该接口用于查询Agent运行时列表。支持按多种条件筛选和分页查询。
        **适用场景：**
        根据Agent运行时名称查询运行时列表，支持精确匹配和模糊匹配。
        根据Agent运行时ID进行精确查询，支持批量查询多个运行时ID。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for ListCoreRuntimes
        :type request: :class:`huaweicloudsdkagentarts.v1.ListCoreRuntimesRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.ListCoreRuntimesResponse`
        """
        http_info = self._list_core_runtimes_http_info(request)
        return self._call_api(**http_info)

    def list_core_runtimes_invoker(self, request):
        http_info = self._list_core_runtimes_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _list_core_runtimes_http_info(cls, request):
        http_info = {
            "method": "GET",
            "resource_path": "/v1/core/runtimes",
            "request_type": request.__class__.__name__,
            "response_type": "ListCoreRuntimesResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}

        query_params = []
        if 'runtime_ids' in local_var_params:
            query_params.append(('runtime_ids', local_var_params['runtime_ids']))
        if 'name' in local_var_params:
            query_params.append(('name', local_var_params['name']))
        if 'offset' in local_var_params:
            query_params.append(('offset', local_var_params['offset']))
        if 'limit' in local_var_params:
            query_params.append(('limit', local_var_params['limit']))
        if 'tag_key_exists' in local_var_params:
            query_params.append(('tag_key_exists', local_var_params['tag_key_exists']))
            collection_formats['tag_key_exists'] = 'multi'
        if 'tag_key_matches' in local_var_params:
            query_params.append(('tag_key_matches', local_var_params['tag_key_matches']))
            collection_formats['tag_key_matches'] = 'multi'
        if 'tag_value_matches' in local_var_params:
            query_params.append(('tag_value_matches', local_var_params['tag_value_matches']))
            collection_formats['tag_value_matches'] = 'multi'
        if 'tag_match_policy' in local_var_params:
            query_params.append(('tag_match_policy', local_var_params['tag_match_policy']))
        if 'match_type' in local_var_params:
            query_params.append(('match_type', local_var_params['match_type']))

        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def list_core_space_builtin_strategies(self, request):
        r"""获取内置记忆策略列表

        返回系统预置的内置记忆策略及其步骤详情，内置策略全局共享。
        内置策略不可修改，用户可根据内置策略创建自定义策略。
        当前包含 5 种内置策略：
        - **Semantic Memory**：语义记忆提取（extraction → consolidation）
        - **User Preference**：用户偏好提取（extraction → consolidation）
        - **Summary**：会话摘要生成（consolidation）
        - **Episodic Memory**：情景记忆提取（extraction → consolidation → reflection）
        - **Procedural Memory**：程序性记忆提取（extraction → consolidation）
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for ListCoreSpaceBuiltinStrategies
        :type request: :class:`huaweicloudsdkagentarts.v1.ListCoreSpaceBuiltinStrategiesRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.ListCoreSpaceBuiltinStrategiesResponse`
        """
        http_info = self._list_core_space_builtin_strategies_http_info(request)
        return self._call_api(**http_info)

    def list_core_space_builtin_strategies_invoker(self, request):
        http_info = self._list_core_space_builtin_strategies_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _list_core_space_builtin_strategies_http_info(cls, request):
        http_info = {
            "method": "GET",
            "resource_path": "/v1/core/space-builtin-strategies",
            "request_type": request.__class__.__name__,
            "response_type": "ListCoreSpaceBuiltinStrategiesResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}

        query_params = []
        if 'limit' in local_var_params:
            query_params.append(('limit', local_var_params['limit']))
        if 'offset' in local_var_params:
            query_params.append(('offset', local_var_params['offset']))

        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def list_core_space_by_tags(self, request):
        r"""根据标签查询记忆库列表

        该接口用于根据标签过滤条件查询智能体记忆库的资源列表。
        **适用场景：**
        根据标签条件查找对应的智能体记忆库资源。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for ListCoreSpaceByTags
        :type request: :class:`huaweicloudsdkagentarts.v1.ListCoreSpaceByTagsRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.ListCoreSpaceByTagsResponse`
        """
        http_info = self._list_core_space_by_tags_http_info(request)
        return self._call_api(**http_info)

    def list_core_space_by_tags_invoker(self, request):
        http_info = self._list_core_space_by_tags_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _list_core_space_by_tags_http_info(cls, request):
        http_info = {
            "method": "POST",
            "resource_path": "/v1/memory-space/resource-instances/filter",
            "request_type": request.__class__.__name__,
            "response_type": "ListCoreSpaceByTagsResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}

        query_params = []
        if 'offset' in local_var_params:
            query_params.append(('offset', local_var_params['offset']))
        if 'limit' in local_var_params:
            query_params.append(('limit', local_var_params['limit']))

        header_params = {}

        form_params = {}

        body = None
        if 'body' in local_var_params:
            body = local_var_params['body']
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def list_core_space_jobs(self, request):
        r"""列出异步任务

        分页列出指定Space下的异步任务。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for ListCoreSpaceJobs
        :type request: :class:`huaweicloudsdkagentarts.v1.ListCoreSpaceJobsRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.ListCoreSpaceJobsResponse`
        """
        http_info = self._list_core_space_jobs_http_info(request)
        return self._call_api(**http_info)

    def list_core_space_jobs_invoker(self, request):
        http_info = self._list_core_space_jobs_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _list_core_space_jobs_http_info(cls, request):
        http_info = {
            "method": "GET",
            "resource_path": "/v1/core/spaces/{space_id}/jobs",
            "request_type": request.__class__.__name__,
            "response_type": "ListCoreSpaceJobsResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'space_id' in local_var_params:
            path_params['space_id'] = local_var_params['space_id']

        query_params = []
        if 'limit' in local_var_params:
            query_params.append(('limit', local_var_params['limit']))
        if 'offset' in local_var_params:
            query_params.append(('offset', local_var_params['offset']))
        if 'status' in local_var_params:
            query_params.append(('status', local_var_params['status']))
        if 'job_name' in local_var_params:
            query_params.append(('job_name', local_var_params['job_name']))

        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def list_core_space_memories(self, request):
        r"""列出记忆

        该接口用于分页列出指定 Space 中的长期记忆记录，在需要浏览或管理记忆空间下的所有记忆、按 Actor 或 Session 维度筛选记忆时使用。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for ListCoreSpaceMemories
        :type request: :class:`huaweicloudsdkagentarts.v1.ListCoreSpaceMemoriesRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.ListCoreSpaceMemoriesResponse`
        """
        http_info = self._list_core_space_memories_http_info(request)
        return self._call_api(**http_info)

    def list_core_space_memories_invoker(self, request):
        http_info = self._list_core_space_memories_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _list_core_space_memories_http_info(cls, request):
        http_info = {
            "method": "GET",
            "resource_path": "/v1/core/spaces/{space_id}/memories",
            "request_type": request.__class__.__name__,
            "response_type": "ListCoreSpaceMemoriesResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'space_id' in local_var_params:
            path_params['space_id'] = local_var_params['space_id']

        query_params = []
        if 'strategy_type' in local_var_params:
            query_params.append(('strategy_type', local_var_params['strategy_type']))
        if 'strategy_id' in local_var_params:
            query_params.append(('strategy_id', local_var_params['strategy_id']))
        if 'actor_id' in local_var_params:
            query_params.append(('actor_id', local_var_params['actor_id']))
        if 'assistant_id' in local_var_params:
            query_params.append(('assistant_id', local_var_params['assistant_id']))
        if 'session_id' in local_var_params:
            query_params.append(('session_id', local_var_params['session_id']))
        if 'start_time' in local_var_params:
            query_params.append(('start_time', local_var_params['start_time']))
        if 'end_time' in local_var_params:
            query_params.append(('end_time', local_var_params['end_time']))
        if 'sort_by' in local_var_params:
            query_params.append(('sort_by', local_var_params['sort_by']))
        if 'sort_order' in local_var_params:
            query_params.append(('sort_order', local_var_params['sort_order']))
        if 'limit' in local_var_params:
            query_params.append(('limit', local_var_params['limit']))
        if 'offset' in local_var_params:
            query_params.append(('offset', local_var_params['offset']))

        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def list_core_space_tags(self, request):
        r"""查询记忆库标签列表

        该接口用于查询记忆库的资源标签。
        **适用场景：**
        查询记忆库的资源标签。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for ListCoreSpaceTags
        :type request: :class:`huaweicloudsdkagentarts.v1.ListCoreSpaceTagsRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.ListCoreSpaceTagsResponse`
        """
        http_info = self._list_core_space_tags_http_info(request)
        return self._call_api(**http_info)

    def list_core_space_tags_invoker(self, request):
        http_info = self._list_core_space_tags_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _list_core_space_tags_http_info(cls, request):
        http_info = {
            "method": "GET",
            "resource_path": "/v1/memory-space/{space_id}/tags",
            "request_type": request.__class__.__name__,
            "response_type": "ListCoreSpaceTagsResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'space_id' in local_var_params:
            path_params['space_id'] = local_var_params['space_id']

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def list_core_spaces(self, request):
        r"""列出所有Space

        查询租户下的所有记忆库信息，支持分页查询。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for ListCoreSpaces
        :type request: :class:`huaweicloudsdkagentarts.v1.ListCoreSpacesRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.ListCoreSpacesResponse`
        """
        http_info = self._list_core_spaces_http_info(request)
        return self._call_api(**http_info)

    def list_core_spaces_invoker(self, request):
        http_info = self._list_core_spaces_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _list_core_spaces_http_info(cls, request):
        http_info = {
            "method": "GET",
            "resource_path": "/v1/core/spaces",
            "request_type": request.__class__.__name__,
            "response_type": "ListCoreSpacesResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}

        query_params = []
        if 'limit' in local_var_params:
            query_params.append(('limit', local_var_params['limit']))
        if 'offset' in local_var_params:
            query_params.append(('offset', local_var_params['offset']))
        if 'tag_key_exists' in local_var_params:
            query_params.append(('tag_key_exists', local_var_params['tag_key_exists']))
            collection_formats['tag_key_exists'] = 'multi'
        if 'tag_key_matches' in local_var_params:
            query_params.append(('tag_key_matches', local_var_params['tag_key_matches']))
            collection_formats['tag_key_matches'] = 'multi'
        if 'tag_value_matches' in local_var_params:
            query_params.append(('tag_value_matches', local_var_params['tag_value_matches']))
            collection_formats['tag_value_matches'] = 'multi'
        if 'tag_match_policy' in local_var_params:
            query_params.append(('tag_match_policy', local_var_params['tag_match_policy']))
        if 'id' in local_var_params:
            query_params.append(('id', local_var_params['id']))
            collection_formats['id'] = 'multi'
        if 'name' in local_var_params:
            query_params.append(('name', local_var_params['name']))
        if 'status' in local_var_params:
            query_params.append(('status', local_var_params['status']))
            collection_formats['status'] = 'multi'

        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def list_core_tool_supported_features(self, request):
        r"""查询工具支持特性列表

        查询工具支持特性列表
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for ListCoreToolSupportedFeatures
        :type request: :class:`huaweicloudsdkagentarts.v1.ListCoreToolSupportedFeaturesRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.ListCoreToolSupportedFeaturesResponse`
        """
        http_info = self._list_core_tool_supported_features_http_info(request)
        return self._call_api(**http_info)

    def list_core_tool_supported_features_invoker(self, request):
        http_info = self._list_core_tool_supported_features_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _list_core_tool_supported_features_http_info(cls, request):
        http_info = {
            "method": "GET",
            "resource_path": "/v1/core/tool-supported-features",
            "request_type": request.__class__.__name__,
            "response_type": "ListCoreToolSupportedFeaturesResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}

        query_params = []
        if 'tool_id' in local_var_params:
            query_params.append(('tool_id', local_var_params['tool_id']))
        if 'limit' in local_var_params:
            query_params.append(('limit', local_var_params['limit']))
        if 'offset' in local_var_params:
            query_params.append(('offset', local_var_params['offset']))

        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def list_custom_model_provider_models(self, request):
        r"""列出所有模型服务

        检索所有模型服务，支持可选的过滤和分页功能。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for ListCustomModelProviderModels
        :type request: :class:`huaweicloudsdkagentarts.v1.ListCustomModelProviderModelsRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.ListCustomModelProviderModelsResponse`
        """
        http_info = self._list_custom_model_provider_models_http_info(request)
        return self._call_api(**http_info)

    def list_custom_model_provider_models_invoker(self, request):
        http_info = self._list_custom_model_provider_models_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _list_custom_model_provider_models_http_info(cls, request):
        http_info = {
            "method": "GET",
            "resource_path": "/v1/core/custom-model-providers/{custom_model_provider_id}/models",
            "request_type": request.__class__.__name__,
            "response_type": "ListCustomModelProviderModelsResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'custom_model_provider_id' in local_var_params:
            path_params['custom_model_provider_id'] = local_var_params['custom_model_provider_id']

        query_params = []
        if 'id' in local_var_params:
            query_params.append(('id', local_var_params['id']))
        if 'model_service_name' in local_var_params:
            query_params.append(('model_service_name', local_var_params['model_service_name']))
        if 'limit' in local_var_params:
            query_params.append(('limit', local_var_params['limit']))
        if 'offset' in local_var_params:
            query_params.append(('offset', local_var_params['offset']))

        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def list_custom_model_provider_tags(self, request):
        r"""查询模型提供商标签列表

        查询模型提供商标签列表。**适用场景：** 查询指定模型提供商资源的标签。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for ListCustomModelProviderTags
        :type request: :class:`huaweicloudsdkagentarts.v1.ListCustomModelProviderTagsRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.ListCustomModelProviderTagsResponse`
        """
        http_info = self._list_custom_model_provider_tags_http_info(request)
        return self._call_api(**http_info)

    def list_custom_model_provider_tags_invoker(self, request):
        http_info = self._list_custom_model_provider_tags_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _list_custom_model_provider_tags_http_info(cls, request):
        http_info = {
            "method": "GET",
            "resource_path": "/v1/custom-model-providers/{custom_model_provider_id}/tags",
            "request_type": request.__class__.__name__,
            "response_type": "ListCustomModelProviderTagsResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'custom_model_provider_id' in local_var_params:
            path_params['custom_model_provider_id'] = local_var_params['custom_model_provider_id']

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def list_custom_model_providers(self, request):
        r"""列出所有模型提供商

        检索所有模型提供商，支持可选的过滤和分页功能。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for ListCustomModelProviders
        :type request: :class:`huaweicloudsdkagentarts.v1.ListCustomModelProvidersRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.ListCustomModelProvidersResponse`
        """
        http_info = self._list_custom_model_providers_http_info(request)
        return self._call_api(**http_info)

    def list_custom_model_providers_invoker(self, request):
        http_info = self._list_custom_model_providers_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _list_custom_model_providers_http_info(cls, request):
        http_info = {
            "method": "GET",
            "resource_path": "/v1/core/custom-model-providers",
            "request_type": request.__class__.__name__,
            "response_type": "ListCustomModelProvidersResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}

        query_params = []
        if 'name' in local_var_params:
            query_params.append(('name', local_var_params['name']))
        if 'id' in local_var_params:
            query_params.append(('id', local_var_params['id']))
        if 'tag_key_exists' in local_var_params:
            query_params.append(('tag_key_exists', local_var_params['tag_key_exists']))
            collection_formats['tag_key_exists'] = 'multi'
        if 'tag_key_matches' in local_var_params:
            query_params.append(('tag_key_matches', local_var_params['tag_key_matches']))
            collection_formats['tag_key_matches'] = 'multi'
        if 'tag_value_matches' in local_var_params:
            query_params.append(('tag_value_matches', local_var_params['tag_value_matches']))
            collection_formats['tag_value_matches'] = 'multi'
        if 'tag_match_policy' in local_var_params:
            query_params.append(('tag_match_policy', local_var_params['tag_match_policy']))
        if 'limit' in local_var_params:
            query_params.append(('limit', local_var_params['limit']))
        if 'offset' in local_var_params:
            query_params.append(('offset', local_var_params['offset']))

        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def list_custom_model_providers_by_tags(self, request):
        r"""根据标签查询模型提供商列表

        根据标签过滤条件查询模型提供商列表。**适用场景：** 根据标签条件查找对应模型提供商资源。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for ListCustomModelProvidersByTags
        :type request: :class:`huaweicloudsdkagentarts.v1.ListCustomModelProvidersByTagsRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.ListCustomModelProvidersByTagsResponse`
        """
        http_info = self._list_custom_model_providers_by_tags_http_info(request)
        return self._call_api(**http_info)

    def list_custom_model_providers_by_tags_invoker(self, request):
        http_info = self._list_custom_model_providers_by_tags_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _list_custom_model_providers_by_tags_http_info(cls, request):
        http_info = {
            "method": "POST",
            "resource_path": "/v1/custom-model-providers/resource-instances/filter",
            "request_type": request.__class__.__name__,
            "response_type": "ListCustomModelProvidersByTagsResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}

        query_params = []
        if 'offset' in local_var_params:
            query_params.append(('offset', local_var_params['offset']))
        if 'limit' in local_var_params:
            query_params.append(('limit', local_var_params['limit']))

        header_params = {}

        form_params = {}

        body = None
        if 'body' in local_var_params:
            body = local_var_params['body']
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def list_model_management_quotas(self, request):
        r"""查询模型管理配额

        获取当前认证账号的模型提供商、模型代理、模型的有效配额信息，包括配额类型、最小值、最大值、配额值和已使用数量。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for ListModelManagementQuotas
        :type request: :class:`huaweicloudsdkagentarts.v1.ListModelManagementQuotasRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.ListModelManagementQuotasResponse`
        """
        http_info = self._list_model_management_quotas_http_info(request)
        return self._call_api(**http_info)

    def list_model_management_quotas_invoker(self, request):
        http_info = self._list_model_management_quotas_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _list_model_management_quotas_http_info(cls, request):
        http_info = {
            "method": "GET",
            "resource_path": "/v1/core/model-management-quotas",
            "request_type": request.__class__.__name__,
            "response_type": "ListModelManagementQuotasResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}

        query_params = []
        if 'custom_model_provider_id' in local_var_params:
            query_params.append(('custom_model_provider_id', local_var_params['custom_model_provider_id']))
        if 'limit' in local_var_params:
            query_params.append(('limit', local_var_params['limit']))
        if 'offset' in local_var_params:
            query_params.append(('offset', local_var_params['offset']))

        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def reset_core_space_api_key(self, request):
        r"""重置 API Key

        异步重置指定 Space 的 API Key，旧 Key 立即失效。若当前处于由 API Key 认证切换至 IAM 认证的“宽限期”，调用本接口会导致原 API Key 立即失效。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for ResetCoreSpaceApiKey
        :type request: :class:`huaweicloudsdkagentarts.v1.ResetCoreSpaceApiKeyRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.ResetCoreSpaceApiKeyResponse`
        """
        http_info = self._reset_core_space_api_key_http_info(request)
        return self._call_api(**http_info)

    def reset_core_space_api_key_invoker(self, request):
        http_info = self._reset_core_space_api_key_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _reset_core_space_api_key_http_info(cls, request):
        http_info = {
            "method": "POST",
            "resource_path": "/v1/core/spaces/{space_id}/reset-key",
            "request_type": request.__class__.__name__,
            "response_type": "ResetCoreSpaceApiKeyResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'space_id' in local_var_params:
            path_params['space_id'] = local_var_params['space_id']

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def search_core_knowledge_base(self, request):
        r"""检索知识库

        检索知识库。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for SearchCoreKnowledgeBase
        :type request: :class:`huaweicloudsdkagentarts.v1.SearchCoreKnowledgeBaseRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.SearchCoreKnowledgeBaseResponse`
        """
        http_info = self._search_core_knowledge_base_http_info(request)
        return self._call_api(**http_info)

    def search_core_knowledge_base_invoker(self, request):
        http_info = self._search_core_knowledge_base_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _search_core_knowledge_base_http_info(cls, request):
        http_info = {
            "method": "POST",
            "resource_path": "/v1/core/knowledge-bases/{knowledge_base_id}/search",
            "request_type": request.__class__.__name__,
            "response_type": "SearchCoreKnowledgeBaseResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'knowledge_base_id' in local_var_params:
            path_params['knowledge_base_id'] = local_var_params['knowledge_base_id']

        query_params = []
        header_params = {}

        form_params = {}

        body = None
        if 'body' in local_var_params:
            body = local_var_params['body']
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = []

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def search_core_space_memories(self, request):
        r"""搜索记忆

        该接口用于基于向量相似度搜索指定 Space 中的长期记忆，在需要通过语义检索找到与查询内容最相关的记忆、为 Agent 提供上下文记忆参考时使用。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for SearchCoreSpaceMemories
        :type request: :class:`huaweicloudsdkagentarts.v1.SearchCoreSpaceMemoriesRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.SearchCoreSpaceMemoriesResponse`
        """
        http_info = self._search_core_space_memories_http_info(request)
        return self._call_api(**http_info)

    def search_core_space_memories_invoker(self, request):
        http_info = self._search_core_space_memories_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _search_core_space_memories_http_info(cls, request):
        http_info = {
            "method": "POST",
            "resource_path": "/v1/core/spaces/{space_id}/memories/search",
            "request_type": request.__class__.__name__,
            "response_type": "SearchCoreSpaceMemoriesResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'space_id' in local_var_params:
            path_params['space_id'] = local_var_params['space_id']

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if 'body' in local_var_params:
            body = local_var_params['body']
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def show_core_agent(self, request):
        r"""获取智能体详情

        根据agent_id获取智能体的详细信息。
        **适用场景：**
        查看某个智能体的完整配置，包括模型、工具、技能、环境绑定、身份认证、记忆等。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for ShowCoreAgent
        :type request: :class:`huaweicloudsdkagentarts.v1.ShowCoreAgentRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.ShowCoreAgentResponse`
        """
        http_info = self._show_core_agent_http_info(request)
        return self._call_api(**http_info)

    def show_core_agent_invoker(self, request):
        http_info = self._show_core_agent_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _show_core_agent_http_info(cls, request):
        http_info = {
            "method": "GET",
            "resource_path": "/v1/core/agents/{agent_id}",
            "request_type": request.__class__.__name__,
            "response_type": "ShowCoreAgentResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'agent_id' in local_var_params:
            path_params['agent_id'] = local_var_params['agent_id']

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def show_core_agent_version(self, request):
        r"""获取智能体版本详情

        根据agent_id和version获取智能体某个历史版本的完整配置快照。
        **适用场景：**
        查看某个历史版本的完整配置详情。
        对比不同版本之间的配置差异。
        基于历史版本重建智能体配置。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for ShowCoreAgentVersion
        :type request: :class:`huaweicloudsdkagentarts.v1.ShowCoreAgentVersionRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.ShowCoreAgentVersionResponse`
        """
        http_info = self._show_core_agent_version_http_info(request)
        return self._call_api(**http_info)

    def show_core_agent_version_invoker(self, request):
        http_info = self._show_core_agent_version_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _show_core_agent_version_http_info(cls, request):
        http_info = {
            "method": "GET",
            "resource_path": "/v1/core/agents/{agent_id}/versions/{version}",
            "request_type": request.__class__.__name__,
            "response_type": "ShowCoreAgentVersionResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'agent_id' in local_var_params:
            path_params['agent_id'] = local_var_params['agent_id']
        if 'version' in local_var_params:
            path_params['version'] = local_var_params['version']

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def show_core_browser(self, request):
        r"""查询浏览器详情

        该API用于查询浏览器详情。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for ShowCoreBrowser
        :type request: :class:`huaweicloudsdkagentarts.v1.ShowCoreBrowserRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.ShowCoreBrowserResponse`
        """
        http_info = self._show_core_browser_http_info(request)
        return self._call_api(**http_info)

    def show_core_browser_invoker(self, request):
        http_info = self._show_core_browser_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _show_core_browser_http_info(cls, request):
        http_info = {
            "method": "GET",
            "resource_path": "/v1/core/browsers/{browser_id}",
            "request_type": request.__class__.__name__,
            "response_type": "ShowCoreBrowserResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'browser_id' in local_var_params:
            path_params['browser_id'] = local_var_params['browser_id']

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def show_core_browser_nums_by_tags(self, request):
        r"""根据标签查询浏览器数量

        该API用于根据标签查询浏览器数量。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for ShowCoreBrowserNumsByTags
        :type request: :class:`huaweicloudsdkagentarts.v1.ShowCoreBrowserNumsByTagsRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.ShowCoreBrowserNumsByTagsResponse`
        """
        http_info = self._show_core_browser_nums_by_tags_http_info(request)
        return self._call_api(**http_info)

    def show_core_browser_nums_by_tags_invoker(self, request):
        http_info = self._show_core_browser_nums_by_tags_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _show_core_browser_nums_by_tags_http_info(cls, request):
        http_info = {
            "method": "POST",
            "resource_path": "/v1/browsers/resource-instances/count",
            "request_type": request.__class__.__name__,
            "response_type": "ShowCoreBrowserNumsByTagsResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if 'body' in local_var_params:
            body = local_var_params['body']
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def show_core_browser_profile(self, request):
        r"""查询浏览器配置详情

        该API用于查询浏览器配置详情。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for ShowCoreBrowserProfile
        :type request: :class:`huaweicloudsdkagentarts.v1.ShowCoreBrowserProfileRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.ShowCoreBrowserProfileResponse`
        """
        http_info = self._show_core_browser_profile_http_info(request)
        return self._call_api(**http_info)

    def show_core_browser_profile_invoker(self, request):
        http_info = self._show_core_browser_profile_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _show_core_browser_profile_http_info(cls, request):
        http_info = {
            "method": "GET",
            "resource_path": "/v1/core/browser-profiles/{profile_id}",
            "request_type": request.__class__.__name__,
            "response_type": "ShowCoreBrowserProfileResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'profile_id' in local_var_params:
            path_params['profile_id'] = local_var_params['profile_id']

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def show_core_browser_profile_nums_by_tags(self, request):
        r"""根据标签查询浏览器配置数量

        该API用于根据标签查询浏览器配置数量。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for ShowCoreBrowserProfileNumsByTags
        :type request: :class:`huaweicloudsdkagentarts.v1.ShowCoreBrowserProfileNumsByTagsRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.ShowCoreBrowserProfileNumsByTagsResponse`
        """
        http_info = self._show_core_browser_profile_nums_by_tags_http_info(request)
        return self._call_api(**http_info)

    def show_core_browser_profile_nums_by_tags_invoker(self, request):
        http_info = self._show_core_browser_profile_nums_by_tags_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _show_core_browser_profile_nums_by_tags_http_info(cls, request):
        http_info = {
            "method": "POST",
            "resource_path": "/v1/browser-profiles/resource-instances/count",
            "request_type": request.__class__.__name__,
            "response_type": "ShowCoreBrowserProfileNumsByTagsResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if 'body' in local_var_params:
            body = local_var_params['body']
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def show_core_browser_session(self, request):
        r"""查询浏览器会话详情

        该API用于查询浏览器会话详情。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for ShowCoreBrowserSession
        :type request: :class:`huaweicloudsdkagentarts.v1.ShowCoreBrowserSessionRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.ShowCoreBrowserSessionResponse`
        """
        http_info = self._show_core_browser_session_http_info(request)
        return self._call_api(**http_info)

    def show_core_browser_session_invoker(self, request):
        http_info = self._show_core_browser_session_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _show_core_browser_session_http_info(cls, request):
        http_info = {
            "method": "GET",
            "resource_path": "/v1/core/browser/{browser_id}/sessions/{session_id}",
            "request_type": request.__class__.__name__,
            "response_type": "ShowCoreBrowserSessionResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'browser_id' in local_var_params:
            path_params['browser_id'] = local_var_params['browser_id']
        if 'session_id' in local_var_params:
            path_params['session_id'] = local_var_params['session_id']

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def show_core_code_interpreter(self, request):
        r"""查询代码解释器详情

        该API用于查询代码解释器详情。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for ShowCoreCodeInterpreter
        :type request: :class:`huaweicloudsdkagentarts.v1.ShowCoreCodeInterpreterRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.ShowCoreCodeInterpreterResponse`
        """
        http_info = self._show_core_code_interpreter_http_info(request)
        return self._call_api(**http_info)

    def show_core_code_interpreter_invoker(self, request):
        http_info = self._show_core_code_interpreter_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _show_core_code_interpreter_http_info(cls, request):
        http_info = {
            "method": "GET",
            "resource_path": "/v1/core/code-interpreters/{code_interpreter_id}",
            "request_type": request.__class__.__name__,
            "response_type": "ShowCoreCodeInterpreterResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'code_interpreter_id' in local_var_params:
            path_params['code_interpreter_id'] = local_var_params['code_interpreter_id']

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def show_core_code_interpreter_nums_by_tags(self, request):
        r"""根据标签查询代码解释器数量

        该API用于根据标签查询代码解释器数量。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for ShowCoreCodeInterpreterNumsByTags
        :type request: :class:`huaweicloudsdkagentarts.v1.ShowCoreCodeInterpreterNumsByTagsRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.ShowCoreCodeInterpreterNumsByTagsResponse`
        """
        http_info = self._show_core_code_interpreter_nums_by_tags_http_info(request)
        return self._call_api(**http_info)

    def show_core_code_interpreter_nums_by_tags_invoker(self, request):
        http_info = self._show_core_code_interpreter_nums_by_tags_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _show_core_code_interpreter_nums_by_tags_http_info(cls, request):
        http_info = {
            "method": "POST",
            "resource_path": "/v1/code-interpreters/resource-instances/count",
            "request_type": request.__class__.__name__,
            "response_type": "ShowCoreCodeInterpreterNumsByTagsResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if 'body' in local_var_params:
            body = local_var_params['body']
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def show_core_environment(self, request):
        r"""获取环境详情

        根据environment_id获取环境的详细信息。
        **适用场景：**
        查看某个环境的完整配置，包括入网网关、出网配置和SessionStorage开关。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for ShowCoreEnvironment
        :type request: :class:`huaweicloudsdkagentarts.v1.ShowCoreEnvironmentRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.ShowCoreEnvironmentResponse`
        """
        http_info = self._show_core_environment_http_info(request)
        return self._call_api(**http_info)

    def show_core_environment_invoker(self, request):
        http_info = self._show_core_environment_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _show_core_environment_http_info(cls, request):
        http_info = {
            "method": "GET",
            "resource_path": "/v1/core/environments/{environment_id}",
            "request_type": request.__class__.__name__,
            "response_type": "ShowCoreEnvironmentResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'environment_id' in local_var_params:
            path_params['environment_id'] = local_var_params['environment_id']

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def show_core_environment_nums_by_tags(self, request):
        r"""查询Environment资源实例数量

        该接口用于根据标签过滤条件查询运行环境资源的数量。
        **适用场景：**
        根据标签条件统计运行环境资源数量。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for ShowCoreEnvironmentNumsByTags
        :type request: :class:`huaweicloudsdkagentarts.v1.ShowCoreEnvironmentNumsByTagsRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.ShowCoreEnvironmentNumsByTagsResponse`
        """
        http_info = self._show_core_environment_nums_by_tags_http_info(request)
        return self._call_api(**http_info)

    def show_core_environment_nums_by_tags_invoker(self, request):
        http_info = self._show_core_environment_nums_by_tags_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _show_core_environment_nums_by_tags_http_info(cls, request):
        http_info = {
            "method": "POST",
            "resource_path": "/v1/environments/resource-instances/count",
            "request_type": request.__class__.__name__,
            "response_type": "ShowCoreEnvironmentNumsByTagsResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if 'body' in local_var_params:
            body = local_var_params['body']
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def show_core_gateway(self, request):
        r"""获取网关详情

        通过 ID 获取指定网关的详细信息。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for ShowCoreGateway
        :type request: :class:`huaweicloudsdkagentarts.v1.ShowCoreGatewayRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.ShowCoreGatewayResponse`
        """
        http_info = self._show_core_gateway_http_info(request)
        return self._call_api(**http_info)

    def show_core_gateway_invoker(self, request):
        http_info = self._show_core_gateway_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _show_core_gateway_http_info(cls, request):
        http_info = {
            "method": "GET",
            "resource_path": "/v1/core/gateways/{gateway_id}",
            "request_type": request.__class__.__name__,
            "response_type": "ShowCoreGatewayResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'gateway_id' in local_var_params:
            path_params['gateway_id'] = local_var_params['gateway_id']

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def show_core_gateway_nums_by_tags(self, request):
        r"""根据标签查询网关数量

        根据标签查询网关数量。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for ShowCoreGatewayNumsByTags
        :type request: :class:`huaweicloudsdkagentarts.v1.ShowCoreGatewayNumsByTagsRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.ShowCoreGatewayNumsByTagsResponse`
        """
        http_info = self._show_core_gateway_nums_by_tags_http_info(request)
        return self._call_api(**http_info)

    def show_core_gateway_nums_by_tags_invoker(self, request):
        http_info = self._show_core_gateway_nums_by_tags_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _show_core_gateway_nums_by_tags_http_info(cls, request):
        http_info = {
            "method": "POST",
            "resource_path": "/v1/gateways/resource-instances/count",
            "request_type": request.__class__.__name__,
            "response_type": "ShowCoreGatewayNumsByTagsResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if 'body' in local_var_params:
            body = local_var_params['body']
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def show_core_gateway_target(self, request):
        r"""获取目标服务详情

        获取指定目标服务的详细信息。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for ShowCoreGatewayTarget
        :type request: :class:`huaweicloudsdkagentarts.v1.ShowCoreGatewayTargetRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.ShowCoreGatewayTargetResponse`
        """
        http_info = self._show_core_gateway_target_http_info(request)
        return self._call_api(**http_info)

    def show_core_gateway_target_invoker(self, request):
        http_info = self._show_core_gateway_target_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _show_core_gateway_target_http_info(cls, request):
        http_info = {
            "method": "GET",
            "resource_path": "/v1/core/gateways/{gateway_id}/targets/{target_id}",
            "request_type": request.__class__.__name__,
            "response_type": "ShowCoreGatewayTargetResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'gateway_id' in local_var_params:
            path_params['gateway_id'] = local_var_params['gateway_id']
        if 'target_id' in local_var_params:
            path_params['target_id'] = local_var_params['target_id']

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def show_core_ingress(self, request):
        r"""查询网关详情

        该接口用于根据ingress_id查询Ingress的详细信息。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for ShowCoreIngress
        :type request: :class:`huaweicloudsdkagentarts.v1.ShowCoreIngressRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.ShowCoreIngressResponse`
        """
        http_info = self._show_core_ingress_http_info(request)
        return self._call_api(**http_info)

    def show_core_ingress_invoker(self, request):
        http_info = self._show_core_ingress_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _show_core_ingress_http_info(cls, request):
        http_info = {
            "method": "GET",
            "resource_path": "/v1/core/ingresses/{ingress_id}",
            "request_type": request.__class__.__name__,
            "response_type": "ShowCoreIngressResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'ingress_id' in local_var_params:
            path_params['ingress_id'] = local_var_params['ingress_id']

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def show_core_ingress_network(self, request):
        r"""查询VPC入站网络详情

        该接口用于根据网关ID以及入站网络ID查询某一个具体的Agent网关入站网络详情。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for ShowCoreIngressNetwork
        :type request: :class:`huaweicloudsdkagentarts.v1.ShowCoreIngressNetworkRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.ShowCoreIngressNetworkResponse`
        """
        http_info = self._show_core_ingress_network_http_info(request)
        return self._call_api(**http_info)

    def show_core_ingress_network_invoker(self, request):
        http_info = self._show_core_ingress_network_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _show_core_ingress_network_http_info(cls, request):
        http_info = {
            "method": "GET",
            "resource_path": "/v1/core/ingresses/{ingress_id}/vpc-networks/{vpc_ingress_network_id}",
            "request_type": request.__class__.__name__,
            "response_type": "ShowCoreIngressNetworkResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'ingress_id' in local_var_params:
            path_params['ingress_id'] = local_var_params['ingress_id']
        if 'vpc_ingress_network_id' in local_var_params:
            path_params['vpc_ingress_network_id'] = local_var_params['vpc_ingress_network_id']

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def show_core_knowledge_base(self, request):
        r"""查询知识库详情

        查询知识库详情。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for ShowCoreKnowledgeBase
        :type request: :class:`huaweicloudsdkagentarts.v1.ShowCoreKnowledgeBaseRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.ShowCoreKnowledgeBaseResponse`
        """
        http_info = self._show_core_knowledge_base_http_info(request)
        return self._call_api(**http_info)

    def show_core_knowledge_base_invoker(self, request):
        http_info = self._show_core_knowledge_base_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _show_core_knowledge_base_http_info(cls, request):
        http_info = {
            "method": "GET",
            "resource_path": "/v1/core/knowledge-bases/{knowledge_base_id}",
            "request_type": request.__class__.__name__,
            "response_type": "ShowCoreKnowledgeBaseResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'knowledge_base_id' in local_var_params:
            path_params['knowledge_base_id'] = local_var_params['knowledge_base_id']

        query_params = []
        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = []

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def show_core_knowledge_base_doc_chunk(self, request):
        r"""查询知识库文档切片详情

        查询知识库文档切片的详细信息。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for ShowCoreKnowledgeBaseDocChunk
        :type request: :class:`huaweicloudsdkagentarts.v1.ShowCoreKnowledgeBaseDocChunkRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.ShowCoreKnowledgeBaseDocChunkResponse`
        """
        http_info = self._show_core_knowledge_base_doc_chunk_http_info(request)
        return self._call_api(**http_info)

    def show_core_knowledge_base_doc_chunk_invoker(self, request):
        http_info = self._show_core_knowledge_base_doc_chunk_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _show_core_knowledge_base_doc_chunk_http_info(cls, request):
        http_info = {
            "method": "GET",
            "resource_path": "/v1/core/knowledge-bases/{knowledge_base_id}/chunks/{chunk_id}",
            "request_type": request.__class__.__name__,
            "response_type": "ShowCoreKnowledgeBaseDocChunkResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'knowledge_base_id' in local_var_params:
            path_params['knowledge_base_id'] = local_var_params['knowledge_base_id']

        if 'chunk_id' in local_var_params:
            path_params['chunk_id'] = local_var_params['chunk_id']

        query_params = []
        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = []

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def show_core_knowledge_base_doc_job(self, request):
        r"""查询文件导入任务状态

        查询文件导入任务状态，上传知识库文档接口返回job_id后，通过本接口轮询任务处理进度。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for ShowCoreKnowledgeBaseDocJob
        :type request: :class:`huaweicloudsdkagentarts.v1.ShowCoreKnowledgeBaseDocJobRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.ShowCoreKnowledgeBaseDocJobResponse`
        """
        http_info = self._show_core_knowledge_base_doc_job_http_info(request)
        return self._call_api(**http_info)

    def show_core_knowledge_base_doc_job_invoker(self, request):
        http_info = self._show_core_knowledge_base_doc_job_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _show_core_knowledge_base_doc_job_http_info(cls, request):
        http_info = {
            "method": "GET",
            "resource_path": "/v1/core/knowledge-bases/{knowledge_base_id}/docs/job/{job_id}",
            "request_type": request.__class__.__name__,
            "response_type": "ShowCoreKnowledgeBaseDocJobResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'knowledge_base_id' in local_var_params:
            path_params['knowledge_base_id'] = local_var_params['knowledge_base_id']

        if 'job_id' in local_var_params:
            path_params['job_id'] = local_var_params['job_id']

        query_params = []
        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = []

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def show_core_managed_agent_nums_by_tags(self, request):
        r"""查询ManagedAgent资源实例数量

        该接口用于根据标签过滤条件查询托管智能体资源的数量。
        **适用场景：**
        根据标签条件统计托管智能体资源数量。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for ShowCoreManagedAgentNumsByTags
        :type request: :class:`huaweicloudsdkagentarts.v1.ShowCoreManagedAgentNumsByTagsRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.ShowCoreManagedAgentNumsByTagsResponse`
        """
        http_info = self._show_core_managed_agent_nums_by_tags_http_info(request)
        return self._call_api(**http_info)

    def show_core_managed_agent_nums_by_tags_invoker(self, request):
        http_info = self._show_core_managed_agent_nums_by_tags_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _show_core_managed_agent_nums_by_tags_http_info(cls, request):
        http_info = {
            "method": "POST",
            "resource_path": "/v1/managed-agents/resource-instances/count",
            "request_type": request.__class__.__name__,
            "response_type": "ShowCoreManagedAgentNumsByTagsResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if 'body' in local_var_params:
            body = local_var_params['body']
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def show_core_runtime(self, request):
        r"""查询单个runtime及指定版本详情

        该接口用于根据Agent运行时ID查询对应的Agent运行时详细信息。该接口可通过version参数指定查询特定版本，不指定则返回最新版本。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for ShowCoreRuntime
        :type request: :class:`huaweicloudsdkagentarts.v1.ShowCoreRuntimeRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.ShowCoreRuntimeResponse`
        """
        http_info = self._show_core_runtime_http_info(request)
        return self._call_api(**http_info)

    def show_core_runtime_invoker(self, request):
        http_info = self._show_core_runtime_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _show_core_runtime_http_info(cls, request):
        http_info = {
            "method": "GET",
            "resource_path": "/v1/core/runtimes/{runtime_id}",
            "request_type": request.__class__.__name__,
            "response_type": "ShowCoreRuntimeResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'runtime_id' in local_var_params:
            path_params['runtime_id'] = local_var_params['runtime_id']

        query_params = []
        if 'version' in local_var_params:
            query_params.append(('version', local_var_params['version']))

        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def show_core_runtime_endpoint(self, request):
        r"""查询单个runtime访问方式

        该接口用于根据Agent运行时ID和访问方式ID查询对应的Agent运行时访问方式详细信息。
        **适用场景：**
        查询某一个具体的Agent运行时访问方式的详细信息。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for ShowCoreRuntimeEndpoint
        :type request: :class:`huaweicloudsdkagentarts.v1.ShowCoreRuntimeEndpointRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.ShowCoreRuntimeEndpointResponse`
        """
        http_info = self._show_core_runtime_endpoint_http_info(request)
        return self._call_api(**http_info)

    def show_core_runtime_endpoint_invoker(self, request):
        http_info = self._show_core_runtime_endpoint_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _show_core_runtime_endpoint_http_info(cls, request):
        http_info = {
            "method": "GET",
            "resource_path": "/v1/core/runtimes/{runtime_id}/endpoints/{endpoint_id}",
            "request_type": request.__class__.__name__,
            "response_type": "ShowCoreRuntimeEndpointResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'runtime_id' in local_var_params:
            path_params['runtime_id'] = local_var_params['runtime_id']
        if 'endpoint_id' in local_var_params:
            path_params['endpoint_id'] = local_var_params['endpoint_id']

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def show_core_runtime_endpoint_nums_by_tags(self, request):
        r"""查询RuntimeEndpoint资源实例数量

        该接口用于根据标签过滤条件查询智能体运行时访问方式的资源数量。
        **适用场景：**
        根据标签条件查找对应的智能体运行时访问方式资源数量。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for ShowCoreRuntimeEndpointNumsByTags
        :type request: :class:`huaweicloudsdkagentarts.v1.ShowCoreRuntimeEndpointNumsByTagsRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.ShowCoreRuntimeEndpointNumsByTagsResponse`
        """
        http_info = self._show_core_runtime_endpoint_nums_by_tags_http_info(request)
        return self._call_api(**http_info)

    def show_core_runtime_endpoint_nums_by_tags_invoker(self, request):
        http_info = self._show_core_runtime_endpoint_nums_by_tags_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _show_core_runtime_endpoint_nums_by_tags_http_info(cls, request):
        http_info = {
            "method": "POST",
            "resource_path": "/v1/runtime-endpoints/resource-instances/count",
            "request_type": request.__class__.__name__,
            "response_type": "ShowCoreRuntimeEndpointNumsByTagsResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if 'body' in local_var_params:
            body = local_var_params['body']
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def show_core_runtime_nums_by_tags(self, request):
        r"""查询Runtime资源实例数量

        该接口用于根据标签过滤条件查询智能体运行时的资源数量。
        **适用场景：**
        根据标签条件查找对应的智能体运行时资源数量。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for ShowCoreRuntimeNumsByTags
        :type request: :class:`huaweicloudsdkagentarts.v1.ShowCoreRuntimeNumsByTagsRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.ShowCoreRuntimeNumsByTagsResponse`
        """
        http_info = self._show_core_runtime_nums_by_tags_http_info(request)
        return self._call_api(**http_info)

    def show_core_runtime_nums_by_tags_invoker(self, request):
        http_info = self._show_core_runtime_nums_by_tags_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _show_core_runtime_nums_by_tags_http_info(cls, request):
        http_info = {
            "method": "POST",
            "resource_path": "/v1/runtimes/resource-instances/count",
            "request_type": request.__class__.__name__,
            "response_type": "ShowCoreRuntimeNumsByTagsResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if 'body' in local_var_params:
            body = local_var_params['body']
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def show_core_space(self, request):
        r"""获取Space详情

        根据记忆库ID获取记忆库详细信息，包含完整配置和记忆策略。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for ShowCoreSpace
        :type request: :class:`huaweicloudsdkagentarts.v1.ShowCoreSpaceRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.ShowCoreSpaceResponse`
        """
        http_info = self._show_core_space_http_info(request)
        return self._call_api(**http_info)

    def show_core_space_invoker(self, request):
        http_info = self._show_core_space_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _show_core_space_http_info(cls, request):
        http_info = {
            "method": "GET",
            "resource_path": "/v1/core/spaces/{space_id}",
            "request_type": request.__class__.__name__,
            "response_type": "ShowCoreSpaceResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'space_id' in local_var_params:
            path_params['space_id'] = local_var_params['space_id']

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def show_core_space_job(self, request):
        r"""查询异步任务详情

        查询服务异步任务详情。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for ShowCoreSpaceJob
        :type request: :class:`huaweicloudsdkagentarts.v1.ShowCoreSpaceJobRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.ShowCoreSpaceJobResponse`
        """
        http_info = self._show_core_space_job_http_info(request)
        return self._call_api(**http_info)

    def show_core_space_job_invoker(self, request):
        http_info = self._show_core_space_job_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _show_core_space_job_http_info(cls, request):
        http_info = {
            "method": "GET",
            "resource_path": "/v1/core/spaces/{space_id}/job/{job_id}",
            "request_type": request.__class__.__name__,
            "response_type": "ShowCoreSpaceJobResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'space_id' in local_var_params:
            path_params['space_id'] = local_var_params['space_id']
        if 'job_id' in local_var_params:
            path_params['job_id'] = local_var_params['job_id']

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def show_core_space_nums_by_tags(self, request):
        r"""根据标签查询记忆库数量

        该接口用于根据标签过滤条件查询记忆库的资源数量。
        **适用场景：**
        根据标签条件查找对应的记忆库的资源数量。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for ShowCoreSpaceNumsByTags
        :type request: :class:`huaweicloudsdkagentarts.v1.ShowCoreSpaceNumsByTagsRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.ShowCoreSpaceNumsByTagsResponse`
        """
        http_info = self._show_core_space_nums_by_tags_http_info(request)
        return self._call_api(**http_info)

    def show_core_space_nums_by_tags_invoker(self, request):
        http_info = self._show_core_space_nums_by_tags_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _show_core_space_nums_by_tags_http_info(cls, request):
        http_info = {
            "method": "POST",
            "resource_path": "/v1/memory-space/resource-instances/count",
            "request_type": request.__class__.__name__,
            "response_type": "ShowCoreSpaceNumsByTagsResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if 'body' in local_var_params:
            body = local_var_params['body']
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def show_custom_model_provider(self, request):
        r"""获取模型提供商详情

        获取模型提供商详情。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for ShowCustomModelProvider
        :type request: :class:`huaweicloudsdkagentarts.v1.ShowCustomModelProviderRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.ShowCustomModelProviderResponse`
        """
        http_info = self._show_custom_model_provider_http_info(request)
        return self._call_api(**http_info)

    def show_custom_model_provider_invoker(self, request):
        http_info = self._show_custom_model_provider_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _show_custom_model_provider_http_info(cls, request):
        http_info = {
            "method": "GET",
            "resource_path": "/v1/core/custom-model-providers/{custom_model_provider_id}",
            "request_type": request.__class__.__name__,
            "response_type": "ShowCustomModelProviderResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'custom_model_provider_id' in local_var_params:
            path_params['custom_model_provider_id'] = local_var_params['custom_model_provider_id']

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def show_custom_model_provider_model(self, request):
        r"""获取模型服务详情

        获取模型服务详情。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for ShowCustomModelProviderModel
        :type request: :class:`huaweicloudsdkagentarts.v1.ShowCustomModelProviderModelRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.ShowCustomModelProviderModelResponse`
        """
        http_info = self._show_custom_model_provider_model_http_info(request)
        return self._call_api(**http_info)

    def show_custom_model_provider_model_invoker(self, request):
        http_info = self._show_custom_model_provider_model_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _show_custom_model_provider_model_http_info(cls, request):
        http_info = {
            "method": "GET",
            "resource_path": "/v1/core/custom-model-providers/{custom_model_provider_id}/models/{model_id}",
            "request_type": request.__class__.__name__,
            "response_type": "ShowCustomModelProviderModelResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'model_id' in local_var_params:
            path_params['model_id'] = local_var_params['model_id']
        if 'custom_model_provider_id' in local_var_params:
            path_params['custom_model_provider_id'] = local_var_params['custom_model_provider_id']

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def show_custom_model_provider_nums_by_tags(self, request):
        r"""根据标签查询模型提供商数量

        根据标签查询模型提供商数量。**适用场景：** 根据标签条件查找对应模型提供商资源数量。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for ShowCustomModelProviderNumsByTags
        :type request: :class:`huaweicloudsdkagentarts.v1.ShowCustomModelProviderNumsByTagsRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.ShowCustomModelProviderNumsByTagsResponse`
        """
        http_info = self._show_custom_model_provider_nums_by_tags_http_info(request)
        return self._call_api(**http_info)

    def show_custom_model_provider_nums_by_tags_invoker(self, request):
        http_info = self._show_custom_model_provider_nums_by_tags_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _show_custom_model_provider_nums_by_tags_http_info(cls, request):
        http_info = {
            "method": "POST",
            "resource_path": "/v1/custom-model-providers/resource-instances/count",
            "request_type": request.__class__.__name__,
            "response_type": "ShowCustomModelProviderNumsByTagsResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if 'body' in local_var_params:
            body = local_var_params['body']
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def stop_core_browser_session(self, request):
        r"""终止浏览器会话

        该API用于终止浏览器会话。在调用15s后会话终止。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for StopCoreBrowserSession
        :type request: :class:`huaweicloudsdkagentarts.v1.StopCoreBrowserSessionRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.StopCoreBrowserSessionResponse`
        """
        http_info = self._stop_core_browser_session_http_info(request)
        return self._call_api(**http_info)

    def stop_core_browser_session_invoker(self, request):
        http_info = self._stop_core_browser_session_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _stop_core_browser_session_http_info(cls, request):
        http_info = {
            "method": "POST",
            "resource_path": "/v1/core/browser/{browser_id}/sessions/{session_id}/stop",
            "request_type": request.__class__.__name__,
            "response_type": "StopCoreBrowserSessionResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'browser_id' in local_var_params:
            path_params['browser_id'] = local_var_params['browser_id']
        if 'session_id' in local_var_params:
            path_params['session_id'] = local_var_params['session_id']

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def sync_core_gateway_targets(self, request):
        r"""同步网关目标工具列表

        同步网关目标工具列表，同步状态可通过查询目标详情查询。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for SyncCoreGatewayTargets
        :type request: :class:`huaweicloudsdkagentarts.v1.SyncCoreGatewayTargetsRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.SyncCoreGatewayTargetsResponse`
        """
        http_info = self._sync_core_gateway_targets_http_info(request)
        return self._call_api(**http_info)

    def sync_core_gateway_targets_invoker(self, request):
        http_info = self._sync_core_gateway_targets_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _sync_core_gateway_targets_http_info(cls, request):
        http_info = {
            "method": "PUT",
            "resource_path": "/v1/core/gateways/{gateway_id}/synchronize-targets",
            "request_type": request.__class__.__name__,
            "response_type": "SyncCoreGatewayTargetsResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'gateway_id' in local_var_params:
            path_params['gateway_id'] = local_var_params['gateway_id']

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if 'body' in local_var_params:
            body = local_var_params['body']
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def update_core_agent(self, request):
        r"""更新智能体

        根据agent_id更新智能体的配置信息，仅传递需要更新的字段。更新后version自动+1。
        **适用场景：**
        修改智能体的模型配置。
        更新工具列表或技能列表。
        修改系统提示词。
        更新记忆配置或可观测性配置。
        **约束限制**：
        - identity_configuration（入站身份认证）创建后不可修改，传递时忽略。
        - environment_id可切换，切换时要求新旧环境网络配置一致。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for UpdateCoreAgent
        :type request: :class:`huaweicloudsdkagentarts.v1.UpdateCoreAgentRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.UpdateCoreAgentResponse`
        """
        http_info = self._update_core_agent_http_info(request)
        return self._call_api(**http_info)

    def update_core_agent_invoker(self, request):
        http_info = self._update_core_agent_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _update_core_agent_http_info(cls, request):
        http_info = {
            "method": "PUT",
            "resource_path": "/v1/core/agents/{agent_id}",
            "request_type": request.__class__.__name__,
            "response_type": "UpdateCoreAgentResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'agent_id' in local_var_params:
            path_params['agent_id'] = local_var_params['agent_id']

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if 'body' in local_var_params:
            body = local_var_params['body']
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def update_core_browser(self, request):
        r"""更新浏览器

        该API用于更新浏览器配置。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for UpdateCoreBrowser
        :type request: :class:`huaweicloudsdkagentarts.v1.UpdateCoreBrowserRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.UpdateCoreBrowserResponse`
        """
        http_info = self._update_core_browser_http_info(request)
        return self._call_api(**http_info)

    def update_core_browser_invoker(self, request):
        http_info = self._update_core_browser_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _update_core_browser_http_info(cls, request):
        http_info = {
            "method": "PUT",
            "resource_path": "/v1/core/browsers/{browser_id}",
            "request_type": request.__class__.__name__,
            "response_type": "UpdateCoreBrowserResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'browser_id' in local_var_params:
            path_params['browser_id'] = local_var_params['browser_id']

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if 'body' in local_var_params:
            body = local_var_params['body']
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def update_core_code_interpreter(self, request):
        r"""更新代码解释器

        该API用于更新代码解释器配置。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for UpdateCoreCodeInterpreter
        :type request: :class:`huaweicloudsdkagentarts.v1.UpdateCoreCodeInterpreterRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.UpdateCoreCodeInterpreterResponse`
        """
        http_info = self._update_core_code_interpreter_http_info(request)
        return self._call_api(**http_info)

    def update_core_code_interpreter_invoker(self, request):
        http_info = self._update_core_code_interpreter_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _update_core_code_interpreter_http_info(cls, request):
        http_info = {
            "method": "PUT",
            "resource_path": "/v1/core/code-interpreters/{code_interpreter_id}",
            "request_type": request.__class__.__name__,
            "response_type": "UpdateCoreCodeInterpreterResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'code_interpreter_id' in local_var_params:
            path_params['code_interpreter_id'] = local_var_params['code_interpreter_id']

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if 'body' in local_var_params:
            body = local_var_params['body']
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def update_core_environment(self, request):
        r"""更新环境

        根据environment_id更新环境的配置信息，仅传递需要更新的字段。
        **适用场景：**
        修改入网网关ID、出网配置或SessionStorage开关。
        **约束限制**：
        未关联到智能体的环境支持修改。已关联到智能体的环境禁止修改，返回409错误。
        环境不支持版本管理。修改后直接生效，新创建的智能体将使用最新配置。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for UpdateCoreEnvironment
        :type request: :class:`huaweicloudsdkagentarts.v1.UpdateCoreEnvironmentRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.UpdateCoreEnvironmentResponse`
        """
        http_info = self._update_core_environment_http_info(request)
        return self._call_api(**http_info)

    def update_core_environment_invoker(self, request):
        http_info = self._update_core_environment_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _update_core_environment_http_info(cls, request):
        http_info = {
            "method": "PUT",
            "resource_path": "/v1/core/environments/{environment_id}",
            "request_type": request.__class__.__name__,
            "response_type": "UpdateCoreEnvironmentResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'environment_id' in local_var_params:
            path_params['environment_id'] = local_var_params['environment_id']

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if 'body' in local_var_params:
            body = local_var_params['body']
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def update_core_gateway(self, request):
        r"""更新网关

        使用新配置更新现有网关。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for UpdateCoreGateway
        :type request: :class:`huaweicloudsdkagentarts.v1.UpdateCoreGatewayRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.UpdateCoreGatewayResponse`
        """
        http_info = self._update_core_gateway_http_info(request)
        return self._call_api(**http_info)

    def update_core_gateway_invoker(self, request):
        http_info = self._update_core_gateway_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _update_core_gateway_http_info(cls, request):
        http_info = {
            "method": "PUT",
            "resource_path": "/v1/core/gateways/{gateway_id}",
            "request_type": request.__class__.__name__,
            "response_type": "UpdateCoreGatewayResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'gateway_id' in local_var_params:
            path_params['gateway_id'] = local_var_params['gateway_id']

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if 'body' in local_var_params:
            body = local_var_params['body']
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def update_core_gateway_target(self, request):
        r"""更新目标服务

        更新现有目标服务的配置。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for UpdateCoreGatewayTarget
        :type request: :class:`huaweicloudsdkagentarts.v1.UpdateCoreGatewayTargetRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.UpdateCoreGatewayTargetResponse`
        """
        http_info = self._update_core_gateway_target_http_info(request)
        return self._call_api(**http_info)

    def update_core_gateway_target_invoker(self, request):
        http_info = self._update_core_gateway_target_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _update_core_gateway_target_http_info(cls, request):
        http_info = {
            "method": "PUT",
            "resource_path": "/v1/core/gateways/{gateway_id}/targets/{target_id}",
            "request_type": request.__class__.__name__,
            "response_type": "UpdateCoreGatewayTargetResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'gateway_id' in local_var_params:
            path_params['gateway_id'] = local_var_params['gateway_id']
        if 'target_id' in local_var_params:
            path_params['target_id'] = local_var_params['target_id']

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if 'body' in local_var_params:
            body = local_var_params['body']
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def update_core_ingress(self, request):
        r"""更新网关

        该接口用于根据ingress_id更新Ingress的配置信息。（异步接口）
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for UpdateCoreIngress
        :type request: :class:`huaweicloudsdkagentarts.v1.UpdateCoreIngressRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.UpdateCoreIngressResponse`
        """
        http_info = self._update_core_ingress_http_info(request)
        return self._call_api(**http_info)

    def update_core_ingress_invoker(self, request):
        http_info = self._update_core_ingress_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _update_core_ingress_http_info(cls, request):
        http_info = {
            "method": "PUT",
            "resource_path": "/v1/core/ingresses/{ingress_id}",
            "request_type": request.__class__.__name__,
            "response_type": "UpdateCoreIngressResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'ingress_id' in local_var_params:
            path_params['ingress_id'] = local_var_params['ingress_id']

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if 'body' in local_var_params:
            body = local_var_params['body']
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def update_core_knowledge_base(self, request):
        r"""修改知识库

        修改知识库，仅支持修改知识库描述。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for UpdateCoreKnowledgeBase
        :type request: :class:`huaweicloudsdkagentarts.v1.UpdateCoreKnowledgeBaseRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.UpdateCoreKnowledgeBaseResponse`
        """
        http_info = self._update_core_knowledge_base_http_info(request)
        return self._call_api(**http_info)

    def update_core_knowledge_base_invoker(self, request):
        http_info = self._update_core_knowledge_base_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _update_core_knowledge_base_http_info(cls, request):
        http_info = {
            "method": "PUT",
            "resource_path": "/v1/core/knowledge-bases/{knowledge_base_id}",
            "request_type": request.__class__.__name__,
            "response_type": "UpdateCoreKnowledgeBaseResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'knowledge_base_id' in local_var_params:
            path_params['knowledge_base_id'] = local_var_params['knowledge_base_id']

        query_params = []
        header_params = {}

        form_params = {}

        body = None
        if 'body' in local_var_params:
            body = local_var_params['body']
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = []

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def update_core_knowledge_base_doc_chunk(self, request):
        r"""修改知识文件的切片

        修改知识文件的切片。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for UpdateCoreKnowledgeBaseDocChunk
        :type request: :class:`huaweicloudsdkagentarts.v1.UpdateCoreKnowledgeBaseDocChunkRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.UpdateCoreKnowledgeBaseDocChunkResponse`
        """
        http_info = self._update_core_knowledge_base_doc_chunk_http_info(request)
        return self._call_api(**http_info)

    def update_core_knowledge_base_doc_chunk_invoker(self, request):
        http_info = self._update_core_knowledge_base_doc_chunk_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _update_core_knowledge_base_doc_chunk_http_info(cls, request):
        http_info = {
            "method": "PUT",
            "resource_path": "/v1/core/knowledge-bases/{knowledge_base_id}/docs/{doc_id}/chunks/{chunk_id}",
            "request_type": request.__class__.__name__,
            "response_type": "UpdateCoreKnowledgeBaseDocChunkResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'knowledge_base_id' in local_var_params:
            path_params['knowledge_base_id'] = local_var_params['knowledge_base_id']

        if 'doc_id' in local_var_params:
            path_params['doc_id'] = local_var_params['doc_id']

        if 'chunk_id' in local_var_params:
            path_params['chunk_id'] = local_var_params['chunk_id']

        query_params = []
        header_params = {}

        form_params = {}

        body = None
        if 'body' in local_var_params:
            body = local_var_params['body']
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = []

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def update_core_runtime(self, request):
        r"""更新runtime

        该接口用于根据Agent运行时ID修改对应的Agent运行时的配置信息，支持修改Agent镜像，网络配置，运行时委托，环境变量，可观测配置。该接口每次调用会生成一个新的运行时版本（更新tags除外）。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for UpdateCoreRuntime
        :type request: :class:`huaweicloudsdkagentarts.v1.UpdateCoreRuntimeRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.UpdateCoreRuntimeResponse`
        """
        http_info = self._update_core_runtime_http_info(request)
        return self._call_api(**http_info)

    def update_core_runtime_invoker(self, request):
        http_info = self._update_core_runtime_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _update_core_runtime_http_info(cls, request):
        http_info = {
            "method": "PUT",
            "resource_path": "/v1/core/runtimes/{runtime_id}",
            "request_type": request.__class__.__name__,
            "response_type": "UpdateCoreRuntimeResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'runtime_id' in local_var_params:
            path_params['runtime_id'] = local_var_params['runtime_id']

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if 'body' in local_var_params:
            body = local_var_params['body']
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def update_core_runtime_endpoint(self, request):
        r"""更新runtime访问方式

        该接口用于根据Agent运行时ID和访问方式ID修改对应的Agent运行时访问方式的配置信息，支持修改访问方式对应的版本信息以及多版本之间的权重分配信息。
        **适用场景：**
        修改某一个具体的Agent运行时访问方式的绑定版本。
        修改某一个具体的Agent运行时访问方式的多版本权重配置。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for UpdateCoreRuntimeEndpoint
        :type request: :class:`huaweicloudsdkagentarts.v1.UpdateCoreRuntimeEndpointRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.UpdateCoreRuntimeEndpointResponse`
        """
        http_info = self._update_core_runtime_endpoint_http_info(request)
        return self._call_api(**http_info)

    def update_core_runtime_endpoint_invoker(self, request):
        http_info = self._update_core_runtime_endpoint_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _update_core_runtime_endpoint_http_info(cls, request):
        http_info = {
            "method": "PUT",
            "resource_path": "/v1/core/runtimes/{runtime_id}/endpoints/{endpoint_id}",
            "request_type": request.__class__.__name__,
            "response_type": "UpdateCoreRuntimeEndpointResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'runtime_id' in local_var_params:
            path_params['runtime_id'] = local_var_params['runtime_id']
        if 'endpoint_id' in local_var_params:
            path_params['endpoint_id'] = local_var_params['endpoint_id']

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if 'body' in local_var_params:
            body = local_var_params['body']
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def update_core_space(self, request):
        r"""更新记忆库相关配置

        更新记忆库相关配置，涉及名称、策略等。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for UpdateCoreSpace
        :type request: :class:`huaweicloudsdkagentarts.v1.UpdateCoreSpaceRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.UpdateCoreSpaceResponse`
        """
        http_info = self._update_core_space_http_info(request)
        return self._call_api(**http_info)

    def update_core_space_invoker(self, request):
        http_info = self._update_core_space_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _update_core_space_http_info(cls, request):
        http_info = {
            "method": "PUT",
            "resource_path": "/v1/core/spaces/{space_id}",
            "request_type": request.__class__.__name__,
            "response_type": "UpdateCoreSpaceResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'space_id' in local_var_params:
            path_params['space_id'] = local_var_params['space_id']

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if 'body' in local_var_params:
            body = local_var_params['body']
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def update_core_space_customized_strategy(self, request):
        r"""更新自定义记忆策略

        更新指定Space下的自定义记忆策略配置。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for UpdateCoreSpaceCustomizedStrategy
        :type request: :class:`huaweicloudsdkagentarts.v1.UpdateCoreSpaceCustomizedStrategyRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.UpdateCoreSpaceCustomizedStrategyResponse`
        """
        http_info = self._update_core_space_customized_strategy_http_info(request)
        return self._call_api(**http_info)

    def update_core_space_customized_strategy_invoker(self, request):
        http_info = self._update_core_space_customized_strategy_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _update_core_space_customized_strategy_http_info(cls, request):
        http_info = {
            "method": "PUT",
            "resource_path": "/v1/core/spaces/{space_id}/strategies/customized/{strategy_id}",
            "request_type": request.__class__.__name__,
            "response_type": "UpdateCoreSpaceCustomizedStrategyResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'space_id' in local_var_params:
            path_params['space_id'] = local_var_params['space_id']
        if 'strategy_id' in local_var_params:
            path_params['strategy_id'] = local_var_params['strategy_id']

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if 'body' in local_var_params:
            body = local_var_params['body']
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def update_core_space_network(self, request):
        r"""更新Space网络配置

        更新指定Space的网络访问配置。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for UpdateCoreSpaceNetwork
        :type request: :class:`huaweicloudsdkagentarts.v1.UpdateCoreSpaceNetworkRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.UpdateCoreSpaceNetworkResponse`
        """
        http_info = self._update_core_space_network_http_info(request)
        return self._call_api(**http_info)

    def update_core_space_network_invoker(self, request):
        http_info = self._update_core_space_network_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _update_core_space_network_http_info(cls, request):
        http_info = {
            "method": "PUT",
            "resource_path": "/v1/core/spaces/{space_id}/network",
            "request_type": request.__class__.__name__,
            "response_type": "UpdateCoreSpaceNetworkResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'space_id' in local_var_params:
            path_params['space_id'] = local_var_params['space_id']

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if 'body' in local_var_params:
            body = local_var_params['body']
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def update_custom_model_provider(self, request):
        r"""更新模型提供商

        更新模型提供商。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for UpdateCustomModelProvider
        :type request: :class:`huaweicloudsdkagentarts.v1.UpdateCustomModelProviderRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.UpdateCustomModelProviderResponse`
        """
        http_info = self._update_custom_model_provider_http_info(request)
        return self._call_api(**http_info)

    def update_custom_model_provider_invoker(self, request):
        http_info = self._update_custom_model_provider_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _update_custom_model_provider_http_info(cls, request):
        http_info = {
            "method": "PUT",
            "resource_path": "/v1/core/custom-model-providers/{custom_model_provider_id}",
            "request_type": request.__class__.__name__,
            "response_type": "UpdateCustomModelProviderResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'custom_model_provider_id' in local_var_params:
            path_params['custom_model_provider_id'] = local_var_params['custom_model_provider_id']

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if 'body' in local_var_params:
            body = local_var_params['body']
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def update_custom_model_provider_model(self, request):
        r"""更新模型服务

        更新模型服务。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for UpdateCustomModelProviderModel
        :type request: :class:`huaweicloudsdkagentarts.v1.UpdateCustomModelProviderModelRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.UpdateCustomModelProviderModelResponse`
        """
        http_info = self._update_custom_model_provider_model_http_info(request)
        return self._call_api(**http_info)

    def update_custom_model_provider_model_invoker(self, request):
        http_info = self._update_custom_model_provider_model_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _update_custom_model_provider_model_http_info(cls, request):
        http_info = {
            "method": "PUT",
            "resource_path": "/v1/core/custom-model-providers/{custom_model_provider_id}/models/{model_id}",
            "request_type": request.__class__.__name__,
            "response_type": "UpdateCustomModelProviderModelResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'model_id' in local_var_params:
            path_params['model_id'] = local_var_params['model_id']
        if 'custom_model_provider_id' in local_var_params:
            path_params['custom_model_provider_id'] = local_var_params['custom_model_provider_id']

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if 'body' in local_var_params:
            body = local_var_params['body']
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def update_model_proxy(self, request):
        r"""修改模型代理

        修改模型代理。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for UpdateModelProxy
        :type request: :class:`huaweicloudsdkagentarts.v1.UpdateModelProxyRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.UpdateModelProxyResponse`
        """
        http_info = self._update_model_proxy_http_info(request)
        return self._call_api(**http_info)

    def update_model_proxy_invoker(self, request):
        http_info = self._update_model_proxy_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _update_model_proxy_http_info(cls, request):
        http_info = {
            "method": "PUT",
            "resource_path": "/v1/core/model-proxy/{gateway_id}",
            "request_type": request.__class__.__name__,
            "response_type": "UpdateModelProxyResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'gateway_id' in local_var_params:
            path_params['gateway_id'] = local_var_params['gateway_id']

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if 'body' in local_var_params:
            body = local_var_params['body']
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def create_ops_agent_tuning_task(self, request):
        r"""创建智能体优化任务

        本接口用于创建一个全新的智能体优化任务。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for CreateOpsAgentTuningTask
        :type request: :class:`huaweicloudsdkagentarts.v1.CreateOpsAgentTuningTaskRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.CreateOpsAgentTuningTaskResponse`
        """
        http_info = self._create_ops_agent_tuning_task_http_info(request)
        return self._call_api(**http_info)

    def create_ops_agent_tuning_task_invoker(self, request):
        http_info = self._create_ops_agent_tuning_task_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _create_ops_agent_tuning_task_http_info(cls, request):
        http_info = {
            "method": "POST",
            "resource_path": "/v1/ops/agent-tuning-tasks",
            "request_type": request.__class__.__name__,
            "response_type": "CreateOpsAgentTuningTaskResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if 'body' in local_var_params:
            body = local_var_params['body']
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def delete_ops_agent_tuning_task(self, request):
        r"""删除智能体优化任务

        本接口用于彻底删除指定的智能体优化任务记录，系统会同步清除数据库元数据。删除操作不可恢复，请谨慎操作。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for DeleteOpsAgentTuningTask
        :type request: :class:`huaweicloudsdkagentarts.v1.DeleteOpsAgentTuningTaskRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.DeleteOpsAgentTuningTaskResponse`
        """
        http_info = self._delete_ops_agent_tuning_task_http_info(request)
        return self._call_api(**http_info)

    def delete_ops_agent_tuning_task_invoker(self, request):
        http_info = self._delete_ops_agent_tuning_task_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _delete_ops_agent_tuning_task_http_info(cls, request):
        http_info = {
            "method": "DELETE",
            "resource_path": "/v1/ops/agent-tuning-tasks/{agent_tuning_task_id}",
            "request_type": request.__class__.__name__,
            "response_type": "DeleteOpsAgentTuningTaskResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'agent_tuning_task_id' in local_var_params:
            path_params['agent_tuning_task_id'] = local_var_params['agent_tuning_task_id']

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def execute_ops_agent_tuning_task(self, request):
        r"""执行智能体优化任务

        本接口用于正式触发处于草稿状态的任务，进入实际优化迭代阶段。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for ExecuteOpsAgentTuningTask
        :type request: :class:`huaweicloudsdkagentarts.v1.ExecuteOpsAgentTuningTaskRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.ExecuteOpsAgentTuningTaskResponse`
        """
        http_info = self._execute_ops_agent_tuning_task_http_info(request)
        return self._call_api(**http_info)

    def execute_ops_agent_tuning_task_invoker(self, request):
        http_info = self._execute_ops_agent_tuning_task_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _execute_ops_agent_tuning_task_http_info(cls, request):
        http_info = {
            "method": "POST",
            "resource_path": "/v1/ops/agent-tuning-tasks/{agent_tuning_task_id}/execute",
            "request_type": request.__class__.__name__,
            "response_type": "ExecuteOpsAgentTuningTaskResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'agent_tuning_task_id' in local_var_params:
            path_params['agent_tuning_task_id'] = local_var_params['agent_tuning_task_id']

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def list_ops_agent_tuning_tasks(self, request):
        r"""查询智能体优化任务列表

        本接口用于查询当前租户下的智能体优化任务列表，支持通过任务名称、任务类型和任务状态进行过滤，并支持分页功能。同时，响应中会返回全局状态的分组统计信息。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for ListOpsAgentTuningTasks
        :type request: :class:`huaweicloudsdkagentarts.v1.ListOpsAgentTuningTasksRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.ListOpsAgentTuningTasksResponse`
        """
        http_info = self._list_ops_agent_tuning_tasks_http_info(request)
        return self._call_api(**http_info)

    def list_ops_agent_tuning_tasks_invoker(self, request):
        http_info = self._list_ops_agent_tuning_tasks_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _list_ops_agent_tuning_tasks_http_info(cls, request):
        http_info = {
            "method": "GET",
            "resource_path": "/v1/ops/agent-tuning-tasks",
            "request_type": request.__class__.__name__,
            "response_type": "ListOpsAgentTuningTasksResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}

        query_params = []
        if 'offset' in local_var_params:
            query_params.append(('offset', local_var_params['offset']))
        if 'limit' in local_var_params:
            query_params.append(('limit', local_var_params['limit']))
        if 'name' in local_var_params:
            query_params.append(('name', local_var_params['name']))
        if 'type' in local_var_params:
            query_params.append(('type', local_var_params['type']))
        if 'status' in local_var_params:
            query_params.append(('status', local_var_params['status']))
        if 'analysis_task_id' in local_var_params:
            query_params.append(('analysis_task_id', local_var_params['analysis_task_id']))
        if 'tag_key_exists' in local_var_params:
            query_params.append(('tag_key_exists', local_var_params['tag_key_exists']))
            collection_formats['tag_key_exists'] = 'multi'
        if 'tag_key_matches' in local_var_params:
            query_params.append(('tag_key_matches', local_var_params['tag_key_matches']))
            collection_formats['tag_key_matches'] = 'multi'
        if 'tag_value_matches' in local_var_params:
            query_params.append(('tag_value_matches', local_var_params['tag_value_matches']))
            collection_formats['tag_value_matches'] = 'multi'
        if 'tag_match_policy' in local_var_params:
            query_params.append(('tag_match_policy', local_var_params['tag_match_policy']))

        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def show_ops_agent_tuning_task(self, request):
        r"""查询智能体优化任务详情

        本接口根据唯一ID获取单个智能体优化任务的全量元数据。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for ShowOpsAgentTuningTask
        :type request: :class:`huaweicloudsdkagentarts.v1.ShowOpsAgentTuningTaskRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.ShowOpsAgentTuningTaskResponse`
        """
        http_info = self._show_ops_agent_tuning_task_http_info(request)
        return self._call_api(**http_info)

    def show_ops_agent_tuning_task_invoker(self, request):
        http_info = self._show_ops_agent_tuning_task_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _show_ops_agent_tuning_task_http_info(cls, request):
        http_info = {
            "method": "GET",
            "resource_path": "/v1/ops/agent-tuning-tasks/{agent_tuning_task_id}",
            "request_type": request.__class__.__name__,
            "response_type": "ShowOpsAgentTuningTaskResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'agent_tuning_task_id' in local_var_params:
            path_params['agent_tuning_task_id'] = local_var_params['agent_tuning_task_id']

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def stop_ops_agent_tuning_task(self, request):
        r"""停止智能体优化任务

        本接口用于中断正在运行的智能体优化任务，任务流转为停止状态。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for StopOpsAgentTuningTask
        :type request: :class:`huaweicloudsdkagentarts.v1.StopOpsAgentTuningTaskRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.StopOpsAgentTuningTaskResponse`
        """
        http_info = self._stop_ops_agent_tuning_task_http_info(request)
        return self._call_api(**http_info)

    def stop_ops_agent_tuning_task_invoker(self, request):
        http_info = self._stop_ops_agent_tuning_task_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _stop_ops_agent_tuning_task_http_info(cls, request):
        http_info = {
            "method": "POST",
            "resource_path": "/v1/ops/agent-tuning-tasks/{agent_tuning_task_id}/stop",
            "request_type": request.__class__.__name__,
            "response_type": "StopOpsAgentTuningTaskResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'agent_tuning_task_id' in local_var_params:
            path_params['agent_tuning_task_id'] = local_var_params['agent_tuning_task_id']

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def update_ops_agent_tuning_task(self, request):
        r"""修改智能体优化任务

        本接口用于更新指定任务的具体配置。为确保数据的一致性，系统严格限制仅处于“draft（草稿）”状态的任务才允许被修改。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for UpdateOpsAgentTuningTask
        :type request: :class:`huaweicloudsdkagentarts.v1.UpdateOpsAgentTuningTaskRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.UpdateOpsAgentTuningTaskResponse`
        """
        http_info = self._update_ops_agent_tuning_task_http_info(request)
        return self._call_api(**http_info)

    def update_ops_agent_tuning_task_invoker(self, request):
        http_info = self._update_ops_agent_tuning_task_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _update_ops_agent_tuning_task_http_info(cls, request):
        http_info = {
            "method": "PUT",
            "resource_path": "/v1/ops/agent-tuning-tasks/{agent_tuning_task_id}",
            "request_type": request.__class__.__name__,
            "response_type": "UpdateOpsAgentTuningTaskResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'agent_tuning_task_id' in local_var_params:
            path_params['agent_tuning_task_id'] = local_var_params['agent_tuning_task_id']

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if 'body' in local_var_params:
            body = local_var_params['body']
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def create_ops_analysis_task(self, request):
        r"""创建分析任务

        本接口用于创建一个全新的分析任务。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for CreateOpsAnalysisTask
        :type request: :class:`huaweicloudsdkagentarts.v1.CreateOpsAnalysisTaskRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.CreateOpsAnalysisTaskResponse`
        """
        http_info = self._create_ops_analysis_task_http_info(request)
        return self._call_api(**http_info)

    def create_ops_analysis_task_invoker(self, request):
        http_info = self._create_ops_analysis_task_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _create_ops_analysis_task_http_info(cls, request):
        http_info = {
            "method": "POST",
            "resource_path": "/v1/ops/analysis-tasks",
            "request_type": request.__class__.__name__,
            "response_type": "CreateOpsAnalysisTaskResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if 'body' in local_var_params:
            body = local_var_params['body']
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def delete_ops_analysis_task(self, request):
        r"""删除分析任务

        本接口用于彻底删除指定的分析任务记录，系统会同步清除数据库元数据。删除操作不可恢复，请谨慎操作。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for DeleteOpsAnalysisTask
        :type request: :class:`huaweicloudsdkagentarts.v1.DeleteOpsAnalysisTaskRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.DeleteOpsAnalysisTaskResponse`
        """
        http_info = self._delete_ops_analysis_task_http_info(request)
        return self._call_api(**http_info)

    def delete_ops_analysis_task_invoker(self, request):
        http_info = self._delete_ops_analysis_task_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _delete_ops_analysis_task_http_info(cls, request):
        http_info = {
            "method": "DELETE",
            "resource_path": "/v1/ops/analysis-tasks/{analysis_task_id}",
            "request_type": request.__class__.__name__,
            "response_type": "DeleteOpsAnalysisTaskResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'analysis_task_id' in local_var_params:
            path_params['analysis_task_id'] = local_var_params['analysis_task_id']

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def list_ops_analysis_task_failure_affected_sessions(self, request):
        r"""查询分析任务的结果里的失败会话列表

        本接口用于查询某个分析任务下、某个具体问题的明细信息。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for ListOpsAnalysisTaskFailureAffectedSessions
        :type request: :class:`huaweicloudsdkagentarts.v1.ListOpsAnalysisTaskFailureAffectedSessionsRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.ListOpsAnalysisTaskFailureAffectedSessionsResponse`
        """
        http_info = self._list_ops_analysis_task_failure_affected_sessions_http_info(request)
        return self._call_api(**http_info)

    def list_ops_analysis_task_failure_affected_sessions_invoker(self, request):
        http_info = self._list_ops_analysis_task_failure_affected_sessions_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _list_ops_analysis_task_failure_affected_sessions_http_info(cls, request):
        http_info = {
            "method": "GET",
            "resource_path": "/v1/ops/analysis-tasks/{analysis_task_id}/failures/{error_sub_category_name}/sessions",
            "request_type": request.__class__.__name__,
            "response_type": "ListOpsAnalysisTaskFailureAffectedSessionsResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'analysis_task_id' in local_var_params:
            path_params['analysis_task_id'] = local_var_params['analysis_task_id']
        if 'error_sub_category_name' in local_var_params:
            path_params['error_sub_category_name'] = local_var_params['error_sub_category_name']

        query_params = []
        if 'offset' in local_var_params:
            query_params.append(('offset', local_var_params['offset']))
        if 'limit' in local_var_params:
            query_params.append(('limit', local_var_params['limit']))

        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def list_ops_analysis_task_instances(self, request):
        r"""查询分析任务实例列表

        本接口用于查询指定分析任务下的任务实例列表，支持通过任务状态进行过滤，并支持分页功能。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for ListOpsAnalysisTaskInstances
        :type request: :class:`huaweicloudsdkagentarts.v1.ListOpsAnalysisTaskInstancesRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.ListOpsAnalysisTaskInstancesResponse`
        """
        http_info = self._list_ops_analysis_task_instances_http_info(request)
        return self._call_api(**http_info)

    def list_ops_analysis_task_instances_invoker(self, request):
        http_info = self._list_ops_analysis_task_instances_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _list_ops_analysis_task_instances_http_info(cls, request):
        http_info = {
            "method": "GET",
            "resource_path": "/v1/ops/analysis-tasks/{analysis_task_id}/task-instances",
            "request_type": request.__class__.__name__,
            "response_type": "ListOpsAnalysisTaskInstancesResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'analysis_task_id' in local_var_params:
            path_params['analysis_task_id'] = local_var_params['analysis_task_id']

        query_params = []
        if 'offset' in local_var_params:
            query_params.append(('offset', local_var_params['offset']))
        if 'limit' in local_var_params:
            query_params.append(('limit', local_var_params['limit']))
        if 'status' in local_var_params:
            query_params.append(('status', local_var_params['status']))

        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def list_ops_analysis_tasks(self, request):
        r"""查询分析任务列表

        本接口用于查询当前租户下的分析任务列表，支持通过任务名称、任务状态进行过滤，并支持分页功能。同时，响应中会返回全局状态的分组统计信息。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for ListOpsAnalysisTasks
        :type request: :class:`huaweicloudsdkagentarts.v1.ListOpsAnalysisTasksRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.ListOpsAnalysisTasksResponse`
        """
        http_info = self._list_ops_analysis_tasks_http_info(request)
        return self._call_api(**http_info)

    def list_ops_analysis_tasks_invoker(self, request):
        http_info = self._list_ops_analysis_tasks_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _list_ops_analysis_tasks_http_info(cls, request):
        http_info = {
            "method": "GET",
            "resource_path": "/v1/ops/analysis-tasks",
            "request_type": request.__class__.__name__,
            "response_type": "ListOpsAnalysisTasksResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}

        query_params = []
        if 'offset' in local_var_params:
            query_params.append(('offset', local_var_params['offset']))
        if 'limit' in local_var_params:
            query_params.append(('limit', local_var_params['limit']))
        if 'name' in local_var_params:
            query_params.append(('name', local_var_params['name']))
        if 'status' in local_var_params:
            query_params.append(('status', local_var_params['status']))
        if 'tag_key_exists' in local_var_params:
            query_params.append(('tag_key_exists', local_var_params['tag_key_exists']))
            collection_formats['tag_key_exists'] = 'multi'
        if 'tag_key_matches' in local_var_params:
            query_params.append(('tag_key_matches', local_var_params['tag_key_matches']))
            collection_formats['tag_key_matches'] = 'multi'
        if 'tag_value_matches' in local_var_params:
            query_params.append(('tag_value_matches', local_var_params['tag_value_matches']))
            collection_formats['tag_value_matches'] = 'multi'
        if 'tag_match_policy' in local_var_params:
            query_params.append(('tag_match_policy', local_var_params['tag_match_policy']))

        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def pause_ops_analysis_task(self, request):
        r"""暂停分析任务

        本接口用于暂停周期运行类型的分析任务，任务流转为暂停状态，在其期间不会触发周期任务的执行
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for PauseOpsAnalysisTask
        :type request: :class:`huaweicloudsdkagentarts.v1.PauseOpsAnalysisTaskRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.PauseOpsAnalysisTaskResponse`
        """
        http_info = self._pause_ops_analysis_task_http_info(request)
        return self._call_api(**http_info)

    def pause_ops_analysis_task_invoker(self, request):
        http_info = self._pause_ops_analysis_task_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _pause_ops_analysis_task_http_info(cls, request):
        http_info = {
            "method": "POST",
            "resource_path": "/v1/ops/analysis-tasks/{analysis_task_id}/pause",
            "request_type": request.__class__.__name__,
            "response_type": "PauseOpsAnalysisTaskResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'analysis_task_id' in local_var_params:
            path_params['analysis_task_id'] = local_var_params['analysis_task_id']

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def publish_ops_analysis_task(self, request):
        r"""发布分析任务

        本接口用于正式发布处于草稿状态的任务。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for PublishOpsAnalysisTask
        :type request: :class:`huaweicloudsdkagentarts.v1.PublishOpsAnalysisTaskRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.PublishOpsAnalysisTaskResponse`
        """
        http_info = self._publish_ops_analysis_task_http_info(request)
        return self._call_api(**http_info)

    def publish_ops_analysis_task_invoker(self, request):
        http_info = self._publish_ops_analysis_task_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _publish_ops_analysis_task_http_info(cls, request):
        http_info = {
            "method": "POST",
            "resource_path": "/v1/ops/analysis-tasks/{analysis_task_id}/publish",
            "request_type": request.__class__.__name__,
            "response_type": "PublishOpsAnalysisTaskResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'analysis_task_id' in local_var_params:
            path_params['analysis_task_id'] = local_var_params['analysis_task_id']

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def resume_ops_analysis_task(self, request):
        r"""恢复被暂停的分析任务

        本接口用于让暂停中的分析任务，恢复为会被触发的运行中状态。仅能作用于暂停状态的重复执行类任务上。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for ResumeOpsAnalysisTask
        :type request: :class:`huaweicloudsdkagentarts.v1.ResumeOpsAnalysisTaskRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.ResumeOpsAnalysisTaskResponse`
        """
        http_info = self._resume_ops_analysis_task_http_info(request)
        return self._call_api(**http_info)

    def resume_ops_analysis_task_invoker(self, request):
        http_info = self._resume_ops_analysis_task_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _resume_ops_analysis_task_http_info(cls, request):
        http_info = {
            "method": "POST",
            "resource_path": "/v1/ops/analysis-tasks/{analysis_task_id}/resume",
            "request_type": request.__class__.__name__,
            "response_type": "ResumeOpsAnalysisTaskResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'analysis_task_id' in local_var_params:
            path_params['analysis_task_id'] = local_var_params['analysis_task_id']

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def show_ops_analysis_task(self, request):
        r"""查询分析任务详情

        本接口根据唯一ID获取单个分析任务的全量元数据。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for ShowOpsAnalysisTask
        :type request: :class:`huaweicloudsdkagentarts.v1.ShowOpsAnalysisTaskRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.ShowOpsAnalysisTaskResponse`
        """
        http_info = self._show_ops_analysis_task_http_info(request)
        return self._call_api(**http_info)

    def show_ops_analysis_task_invoker(self, request):
        http_info = self._show_ops_analysis_task_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _show_ops_analysis_task_http_info(cls, request):
        http_info = {
            "method": "GET",
            "resource_path": "/v1/ops/analysis-tasks/{analysis_task_id}",
            "request_type": request.__class__.__name__,
            "response_type": "ShowOpsAnalysisTaskResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'analysis_task_id' in local_var_params:
            path_params['analysis_task_id'] = local_var_params['analysis_task_id']

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def start_ops_agent_tuning_task_for_analysis_task(self, request):
        r"""根据分析任务自动创建智能体优化任务

        本接口用于根据分析任务自动创建智能体优化任务。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for StartOpsAgentTuningTaskForAnalysisTask
        :type request: :class:`huaweicloudsdkagentarts.v1.StartOpsAgentTuningTaskForAnalysisTaskRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.StartOpsAgentTuningTaskForAnalysisTaskResponse`
        """
        http_info = self._start_ops_agent_tuning_task_for_analysis_task_http_info(request)
        return self._call_api(**http_info)

    def start_ops_agent_tuning_task_for_analysis_task_invoker(self, request):
        http_info = self._start_ops_agent_tuning_task_for_analysis_task_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _start_ops_agent_tuning_task_for_analysis_task_http_info(cls, request):
        http_info = {
            "method": "POST",
            "resource_path": "/v1/ops/analysis-tasks/{analysis_task_id}/tuning",
            "request_type": request.__class__.__name__,
            "response_type": "StartOpsAgentTuningTaskForAnalysisTaskResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'analysis_task_id' in local_var_params:
            path_params['analysis_task_id'] = local_var_params['analysis_task_id']

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def stop_ops_analysis_task(self, request):
        r"""停止分析任务

        本接口用于中断分析任务，任务流转为停止状态。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for StopOpsAnalysisTask
        :type request: :class:`huaweicloudsdkagentarts.v1.StopOpsAnalysisTaskRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.StopOpsAnalysisTaskResponse`
        """
        http_info = self._stop_ops_analysis_task_http_info(request)
        return self._call_api(**http_info)

    def stop_ops_analysis_task_invoker(self, request):
        http_info = self._stop_ops_analysis_task_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _stop_ops_analysis_task_http_info(cls, request):
        http_info = {
            "method": "POST",
            "resource_path": "/v1/ops/analysis-tasks/{analysis_task_id}/stop",
            "request_type": request.__class__.__name__,
            "response_type": "StopOpsAnalysisTaskResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'analysis_task_id' in local_var_params:
            path_params['analysis_task_id'] = local_var_params['analysis_task_id']

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def update_ops_analysis_task(self, request):
        r"""修改分析任务

        本接口用于更新指定任务的具体配置。为确保数据的一致性，系统严格限制仅处于“draft（草稿）”状态的任务才允许被修改。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for UpdateOpsAnalysisTask
        :type request: :class:`huaweicloudsdkagentarts.v1.UpdateOpsAnalysisTaskRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.UpdateOpsAnalysisTaskResponse`
        """
        http_info = self._update_ops_analysis_task_http_info(request)
        return self._call_api(**http_info)

    def update_ops_analysis_task_invoker(self, request):
        http_info = self._update_ops_analysis_task_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _update_ops_analysis_task_http_info(cls, request):
        http_info = {
            "method": "PUT",
            "resource_path": "/v1/ops/analysis-tasks/{analysis_task_id}",
            "request_type": request.__class__.__name__,
            "response_type": "UpdateOpsAnalysisTaskResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'analysis_task_id' in local_var_params:
            path_params['analysis_task_id'] = local_var_params['analysis_task_id']

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if 'body' in local_var_params:
            body = local_var_params['body']
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def batch_create_ops_dataset_items(self, request):
        r"""批量添加评测集条目

        该接口用于向指定评测集的草稿态批量注入数据行，支持增量添加、覆盖更新或基于历史版本还原数据，并强制校验数据与Schema的符合性。
        适用场景：
        - 数据初始化：在创建评测集后，通过API批量导入首批业务数据或基准测试集。
        - 版本回滚：当前草稿数据出现异常时，通过指定源版本ID将评测集内容恢复至特定历史快照。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for BatchCreateOpsDatasetItems
        :type request: :class:`huaweicloudsdkagentarts.v1.BatchCreateOpsDatasetItemsRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.BatchCreateOpsDatasetItemsResponse`
        """
        http_info = self._batch_create_ops_dataset_items_http_info(request)
        return self._call_api(**http_info)

    def batch_create_ops_dataset_items_invoker(self, request):
        http_info = self._batch_create_ops_dataset_items_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _batch_create_ops_dataset_items_http_info(cls, request):
        http_info = {
            "method": "POST",
            "resource_path": "/v1/ops/datasets/{dataset_id}/items",
            "request_type": request.__class__.__name__,
            "response_type": "BatchCreateOpsDatasetItemsResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'dataset_id' in local_var_params:
            path_params['dataset_id'] = local_var_params['dataset_id']

        query_params = []
        if 'source_version_id' in local_var_params:
            query_params.append(('source_version_id', local_var_params['source_version_id']))
        if 'overwrite' in local_var_params:
            query_params.append(('overwrite', local_var_params['overwrite']))

        header_params = {}

        form_params = {}

        body = None
        if 'body' in local_var_params:
            body = local_var_params['body']
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def batch_delete_ops_dataset_items(self, request):
        r"""批量删除评测集条目

        该接口用于通过指定条目ID列表，从当前评测集的草稿版本中批量移除特定的数据行，实现对评测集内容的清理。
        适用场景：
        - 数据清洗：在数据导入后，批量剔除经人工或自动化检测识别出的错误数据、脏数据或重复样本。
        - 评测集优化：根据业务需求对现有的评测资源进行精简，移除测试用例。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for BatchDeleteOpsDatasetItems
        :type request: :class:`huaweicloudsdkagentarts.v1.BatchDeleteOpsDatasetItemsRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.BatchDeleteOpsDatasetItemsResponse`
        """
        http_info = self._batch_delete_ops_dataset_items_http_info(request)
        return self._call_api(**http_info)

    def batch_delete_ops_dataset_items_invoker(self, request):
        http_info = self._batch_delete_ops_dataset_items_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _batch_delete_ops_dataset_items_http_info(cls, request):
        http_info = {
            "method": "DELETE",
            "resource_path": "/v1/ops/datasets/{dataset_id}/items",
            "request_type": request.__class__.__name__,
            "response_type": "BatchDeleteOpsDatasetItemsResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'dataset_id' in local_var_params:
            path_params['dataset_id'] = local_var_params['dataset_id']

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if 'body' in local_var_params:
            body = local_var_params['body']
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def batch_delete_ops_datasets(self, request):
        r"""批量删除评测集

        该接口用于通过指定评测集ID列表批量删除不再使用的评测集资源，清理以释放存储空间。
        适用场景：
        - 资源清理：在业务周期结束或项目归档时，批量清理过时的测试数据。
        - 批量操作：支持一次性处理多个ID，适用于批量删除。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for BatchDeleteOpsDatasets
        :type request: :class:`huaweicloudsdkagentarts.v1.BatchDeleteOpsDatasetsRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.BatchDeleteOpsDatasetsResponse`
        """
        http_info = self._batch_delete_ops_datasets_http_info(request)
        return self._call_api(**http_info)

    def batch_delete_ops_datasets_invoker(self, request):
        http_info = self._batch_delete_ops_datasets_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _batch_delete_ops_datasets_http_info(cls, request):
        http_info = {
            "method": "DELETE",
            "resource_path": "/v1/ops/datasets",
            "request_type": request.__class__.__name__,
            "response_type": "BatchDeleteOpsDatasetsResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if 'body' in local_var_params:
            body = local_var_params['body']
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def batch_delete_ops_synthesis_tasks(self, request):
        r"""批量删除评测集合成任务

        该接口用于通过指定任务ID列表集中清理多个评测集合成任务及其关联的历史记录。
        适用场景：
        - 环境清理：在完成大规模合成实验或多轮对比测试后，批量回收过期的测试任务以释放管理空间。
        - 任务删除：在后台管理系统中，支持用户通过勾选方式一次性销毁多个冗余的任务条目。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for BatchDeleteOpsSynthesisTasks
        :type request: :class:`huaweicloudsdkagentarts.v1.BatchDeleteOpsSynthesisTasksRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.BatchDeleteOpsSynthesisTasksResponse`
        """
        http_info = self._batch_delete_ops_synthesis_tasks_http_info(request)
        return self._call_api(**http_info)

    def batch_delete_ops_synthesis_tasks_invoker(self, request):
        http_info = self._batch_delete_ops_synthesis_tasks_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _batch_delete_ops_synthesis_tasks_http_info(cls, request):
        http_info = {
            "method": "DELETE",
            "resource_path": "/v1/ops/datasets-synthesis",
            "request_type": request.__class__.__name__,
            "response_type": "BatchDeleteOpsSynthesisTasksResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if 'body' in local_var_params:
            body = local_var_params['body']
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def create_ops_dataset(self, request):
        r"""创建评测集

        该接口用于创建结构化评测集，支持定义评测集的字段，为Agent的评估任务提供标准化的数据来源。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for CreateOpsDataset
        :type request: :class:`huaweicloudsdkagentarts.v1.CreateOpsDatasetRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.CreateOpsDatasetResponse`
        """
        http_info = self._create_ops_dataset_http_info(request)
        return self._call_api(**http_info)

    def create_ops_dataset_invoker(self, request):
        http_info = self._create_ops_dataset_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _create_ops_dataset_http_info(cls, request):
        http_info = {
            "method": "POST",
            "resource_path": "/v1/ops/datasets",
            "request_type": request.__class__.__name__,
            "response_type": "CreateOpsDatasetResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if 'body' in local_var_params:
            body = local_var_params['body']
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def create_ops_synthesis_task(self, request):
        r"""创建评测集合成任务

        该接口用于利用大模型能力发起异步的数据合成任务，通过种子数据泛化（Seed-based Generalization）等手段自动生成高质量、多样化的训练或评测样本。
        适用场景：
        - 数据样本扩充：在现有数据量不足时，基于少量种子数据生成大规模同分布的模拟数据，提升模型训练效果。
        - 边界场景覆盖：通过 AI 模拟生成罕见或特定领域的对话记录，增强评测集对极端情况（Edge Cases）的覆盖度。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for CreateOpsSynthesisTask
        :type request: :class:`huaweicloudsdkagentarts.v1.CreateOpsSynthesisTaskRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.CreateOpsSynthesisTaskResponse`
        """
        http_info = self._create_ops_synthesis_task_http_info(request)
        return self._call_api(**http_info)

    def create_ops_synthesis_task_invoker(self, request):
        http_info = self._create_ops_synthesis_task_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _create_ops_synthesis_task_http_info(cls, request):
        http_info = {
            "method": "POST",
            "resource_path": "/v1/ops/datasets-synthesis",
            "request_type": request.__class__.__name__,
            "response_type": "CreateOpsSynthesisTaskResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if 'body' in local_var_params:
            body = local_var_params['body']
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def delete_ops_dataset(self, request):
        r"""删除评测集

        该接口用于通过指定评测集ID彻底删除评测集中的所有的数据条目、Schema定义和历史版本。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for DeleteOpsDataset
        :type request: :class:`huaweicloudsdkagentarts.v1.DeleteOpsDatasetRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.DeleteOpsDatasetResponse`
        """
        http_info = self._delete_ops_dataset_http_info(request)
        return self._call_api(**http_info)

    def delete_ops_dataset_invoker(self, request):
        http_info = self._delete_ops_dataset_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _delete_ops_dataset_http_info(cls, request):
        http_info = {
            "method": "DELETE",
            "resource_path": "/v1/ops/datasets/{dataset_id}",
            "request_type": request.__class__.__name__,
            "response_type": "DeleteOpsDatasetResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'dataset_id' in local_var_params:
            path_params['dataset_id'] = local_var_params['dataset_id']

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def delete_ops_dataset_version(self, request):
        r"""删除评测集版本

        该接口用于永久删除指定的评测集历史版本及其关联的所有条目快照数据。
        适用场景：
        - 合规性清理：根据数据保留政策或合规性要求，物理删除过期的、包含敏感信息的历史数据版本。
        - 删除冗余：在评测集生命周期后期，移除冗余的中间过程版本，保持资产列表的整洁。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for DeleteOpsDatasetVersion
        :type request: :class:`huaweicloudsdkagentarts.v1.DeleteOpsDatasetVersionRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.DeleteOpsDatasetVersionResponse`
        """
        http_info = self._delete_ops_dataset_version_http_info(request)
        return self._call_api(**http_info)

    def delete_ops_dataset_version_invoker(self, request):
        http_info = self._delete_ops_dataset_version_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _delete_ops_dataset_version_http_info(cls, request):
        http_info = {
            "method": "DELETE",
            "resource_path": "/v1/ops/datasets/{dataset_id}/versions/{version_id}",
            "request_type": request.__class__.__name__,
            "response_type": "DeleteOpsDatasetVersionResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'dataset_id' in local_var_params:
            path_params['dataset_id'] = local_var_params['dataset_id']
        if 'version_id' in local_var_params:
            path_params['version_id'] = local_var_params['version_id']

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def delete_ops_synthesis_task(self, request):
        r"""删除评测集合成任务

        该接口用于删除指定的数据集合成任务，通过移除任务记录及其关联的临时数据，实现任务列表清理。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for DeleteOpsSynthesisTask
        :type request: :class:`huaweicloudsdkagentarts.v1.DeleteOpsSynthesisTaskRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.DeleteOpsSynthesisTaskResponse`
        """
        http_info = self._delete_ops_synthesis_task_http_info(request)
        return self._call_api(**http_info)

    def delete_ops_synthesis_task_invoker(self, request):
        http_info = self._delete_ops_synthesis_task_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _delete_ops_synthesis_task_http_info(cls, request):
        http_info = {
            "method": "DELETE",
            "resource_path": "/v1/ops/datasets-synthesis/{synthesis_id}",
            "request_type": request.__class__.__name__,
            "response_type": "DeleteOpsSynthesisTaskResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'synthesis_id' in local_var_params:
            path_params['synthesis_id'] = local_var_params['synthesis_id']

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def import_ops_dataset_items(self, request):
        r"""评测集导入

        该接口用于从本地文件或历史版本中将海量数据批量导入至指定评测集的草稿版本中，支持多种格式解析及灵活的写入模式。
        适用场景：
        - 评测集同步：将存储在OBS（对象存储服务）中的海量生产数据或标注数据自动化同步至评测系统。
        - 评测集更替：利用全量覆盖模式（Overwrite），一键重置当前草稿版本的数据内容。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for ImportOpsDatasetItems
        :type request: :class:`huaweicloudsdkagentarts.v1.ImportOpsDatasetItemsRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.ImportOpsDatasetItemsResponse`
        """
        http_info = self._import_ops_dataset_items_http_info(request)
        return self._call_api(**http_info)

    def import_ops_dataset_items_invoker(self, request):
        http_info = self._import_ops_dataset_items_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _import_ops_dataset_items_http_info(cls, request):
        http_info = {
            "method": "POST",
            "resource_path": "/v1/ops/datasets/{dataset_id}/items/import",
            "request_type": request.__class__.__name__,
            "response_type": "ImportOpsDatasetItemsResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'dataset_id' in local_var_params:
            path_params['dataset_id'] = local_var_params['dataset_id']

        query_params = []
        if 'source_version_id' in local_var_params:
            query_params.append(('source_version_id', local_var_params['source_version_id']))
        if 'overwrite' in local_var_params:
            query_params.append(('overwrite', local_var_params['overwrite']))
        if 'get_obs_url' in local_var_params:
            query_params.append(('get_obs_url', local_var_params['get_obs_url']))
        if 'obs_object_name' in local_var_params:
            query_params.append(('obs_object_name', local_var_params['obs_object_name']))
        if 'obs_file_hash' in local_var_params:
            query_params.append(('obs_file_hash', local_var_params['obs_file_hash']))

        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def import_ops_results(self, request):
        r"""导入结果到评测集

        将条目导入到目标评测集，支持导入到现有评测集或创建新评测集。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for ImportOpsResults
        :type request: :class:`huaweicloudsdkagentarts.v1.ImportOpsResultsRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.ImportOpsResultsResponse`
        """
        http_info = self._import_ops_results_http_info(request)
        return self._call_api(**http_info)

    def import_ops_results_invoker(self, request):
        http_info = self._import_ops_results_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _import_ops_results_http_info(cls, request):
        http_info = {
            "method": "POST",
            "resource_path": "/v1/ops/datasets/import",
            "request_type": request.__class__.__name__,
            "response_type": "ImportOpsResultsResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if 'body' in local_var_params:
            body = local_var_params['body']
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def list_ops_dataset_items(self, request):
        r"""获取评测集条目列表

        该接口用于分页检索指定评测集的具体数据记录，支持查看当前草稿态数据或特定历史发布版本的数据样本。
        适用场景：
        - 内容预览：在评测集详情页分页展示具体的数据行，供用户直观核查数据质量。
        - 版本溯源：通过指定版本ID，检索并对比历史发布版本中的样本数据。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for ListOpsDatasetItems
        :type request: :class:`huaweicloudsdkagentarts.v1.ListOpsDatasetItemsRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.ListOpsDatasetItemsResponse`
        """
        http_info = self._list_ops_dataset_items_http_info(request)
        return self._call_api(**http_info)

    def list_ops_dataset_items_invoker(self, request):
        http_info = self._list_ops_dataset_items_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _list_ops_dataset_items_http_info(cls, request):
        http_info = {
            "method": "GET",
            "resource_path": "/v1/ops/datasets/{dataset_id}/items",
            "request_type": request.__class__.__name__,
            "response_type": "ListOpsDatasetItemsResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'dataset_id' in local_var_params:
            path_params['dataset_id'] = local_var_params['dataset_id']

        query_params = []
        if 'version_id' in local_var_params:
            query_params.append(('version_id', local_var_params['version_id']))
        if 'offset' in local_var_params:
            query_params.append(('offset', local_var_params['offset']))
        if 'limit' in local_var_params:
            query_params.append(('limit', local_var_params['limit']))

        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def list_ops_dataset_items_import_tasks(self, request):
        r"""获取评测集导入任务列表

        该接口用于分页查询指定评测集下所有异步导入任务的执行状态、实时进度及详细统计信息，支持通过任务ID进行精确过滤。
        适用场景：
        - 进度查看：在提交大规模数据导入请求后，实时跟踪任务的完成百分比与当前处理状态。
        - 历史追溯：复盘评测集内容的来源、导入时间及各批次任务的执行结果。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for ListOpsDatasetItemsImportTasks
        :type request: :class:`huaweicloudsdkagentarts.v1.ListOpsDatasetItemsImportTasksRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.ListOpsDatasetItemsImportTasksResponse`
        """
        http_info = self._list_ops_dataset_items_import_tasks_http_info(request)
        return self._call_api(**http_info)

    def list_ops_dataset_items_import_tasks_invoker(self, request):
        http_info = self._list_ops_dataset_items_import_tasks_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _list_ops_dataset_items_import_tasks_http_info(cls, request):
        http_info = {
            "method": "GET",
            "resource_path": "/v1/ops/datasets/{dataset_id}/items/import/tasks",
            "request_type": request.__class__.__name__,
            "response_type": "ListOpsDatasetItemsImportTasksResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'dataset_id' in local_var_params:
            path_params['dataset_id'] = local_var_params['dataset_id']

        query_params = []
        if 'task_id' in local_var_params:
            query_params.append(('task_id', local_var_params['task_id']))

        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def list_ops_dataset_schemas(self, request):
        r"""获取评测集 Schema

        该接口用于专门检索指定评测集信息，获取所有字段的名称、数据类型及约束规则，为数据处理提供标准的Schema视图。
        适用场景：
        - 数据导入校验：在用户上传或导入数据前，核对本地文件格式是否与评测集定义的字段规范一致。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for ListOpsDatasetSchemas
        :type request: :class:`huaweicloudsdkagentarts.v1.ListOpsDatasetSchemasRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.ListOpsDatasetSchemasResponse`
        """
        http_info = self._list_ops_dataset_schemas_http_info(request)
        return self._call_api(**http_info)

    def list_ops_dataset_schemas_invoker(self, request):
        http_info = self._list_ops_dataset_schemas_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _list_ops_dataset_schemas_http_info(cls, request):
        http_info = {
            "method": "GET",
            "resource_path": "/v1/ops/datasets/{dataset_id}/schemas",
            "request_type": request.__class__.__name__,
            "response_type": "ListOpsDatasetSchemasResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'dataset_id' in local_var_params:
            path_params['dataset_id'] = local_var_params['dataset_id']

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def list_ops_dataset_versions(self, request):
        r"""获取评测集版本列表

        接口用于通过分页方式查询指定数据集下所有已成功发布的历史版本记录，按发布时间倒序排列，为用户提供数据集变更历史。
        适用场景：
        - 版本回溯：查看数据集的发布历史，追踪数据集随时间演进的变更记录。
        - 版本差异对比：获取不同版本的ID信息，以便后续调取详情接口进行内容或Schema的差异化分析。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for ListOpsDatasetVersions
        :type request: :class:`huaweicloudsdkagentarts.v1.ListOpsDatasetVersionsRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.ListOpsDatasetVersionsResponse`
        """
        http_info = self._list_ops_dataset_versions_http_info(request)
        return self._call_api(**http_info)

    def list_ops_dataset_versions_invoker(self, request):
        http_info = self._list_ops_dataset_versions_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _list_ops_dataset_versions_http_info(cls, request):
        http_info = {
            "method": "GET",
            "resource_path": "/v1/ops/datasets/{dataset_id}/versions",
            "request_type": request.__class__.__name__,
            "response_type": "ListOpsDatasetVersionsResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'dataset_id' in local_var_params:
            path_params['dataset_id'] = local_var_params['dataset_id']

        query_params = []
        if 'offset' in local_var_params:
            query_params.append(('offset', local_var_params['offset']))
        if 'limit' in local_var_params:
            query_params.append(('limit', local_var_params['limit']))

        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def list_ops_datasets(self, request):
        r"""获取评测集列表

        该接口用于分页查询当前项目下的评测集列表，支持按名称模糊检索和更新人筛选，帮助用户实现对评测集资产的全局视图管理。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for ListOpsDatasets
        :type request: :class:`huaweicloudsdkagentarts.v1.ListOpsDatasetsRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.ListOpsDatasetsResponse`
        """
        http_info = self._list_ops_datasets_http_info(request)
        return self._call_api(**http_info)

    def list_ops_datasets_invoker(self, request):
        http_info = self._list_ops_datasets_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _list_ops_datasets_http_info(cls, request):
        http_info = {
            "method": "GET",
            "resource_path": "/v1/ops/datasets",
            "request_type": request.__class__.__name__,
            "response_type": "ListOpsDatasetsResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}

        query_params = []
        if 'name' in local_var_params:
            query_params.append(('name', local_var_params['name']))
        if 'updated_by' in local_var_params:
            query_params.append(('updated_by', local_var_params['updated_by']))
        if 'offset' in local_var_params:
            query_params.append(('offset', local_var_params['offset']))
        if 'limit' in local_var_params:
            query_params.append(('limit', local_var_params['limit']))

        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def list_ops_synthesis_items(self, request):
        r"""查询合成的条目列表

        该接口用于分页查询特定合成任务所生成的详细条目数据，支持在任务运行中和检索样本内容。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for ListOpsSynthesisItems
        :type request: :class:`huaweicloudsdkagentarts.v1.ListOpsSynthesisItemsRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.ListOpsSynthesisItemsResponse`
        """
        http_info = self._list_ops_synthesis_items_http_info(request)
        return self._call_api(**http_info)

    def list_ops_synthesis_items_invoker(self, request):
        http_info = self._list_ops_synthesis_items_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _list_ops_synthesis_items_http_info(cls, request):
        http_info = {
            "method": "GET",
            "resource_path": "/v1/ops/datasets-synthesis/{synthesis_id}/items",
            "request_type": request.__class__.__name__,
            "response_type": "ListOpsSynthesisItemsResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'synthesis_id' in local_var_params:
            path_params['synthesis_id'] = local_var_params['synthesis_id']

        query_params = []
        if 'offset' in local_var_params:
            query_params.append(('offset', local_var_params['offset']))
        if 'limit' in local_var_params:
            query_params.append(('limit', local_var_params['limit']))

        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def list_ops_synthesis_tasks(self, request):
        r"""查询评测集合成任务列表

        该接口用于分页查询当前租户下所有已提交的评测集合成异步任务，支持按任务名称、状态等多种过滤条件进行检索，提供任务执行进度。
        适用场景：
        - 任务进度查看：在发起大规模数据合成后，通过此接口批量获取任务的运行状态（如：进行中、已完成、已失败）。
        - 历史合成记录管理：复盘并管理过往提交的数据生成任务，审计合成任务的执行频率与成功率。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for ListOpsSynthesisTasks
        :type request: :class:`huaweicloudsdkagentarts.v1.ListOpsSynthesisTasksRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.ListOpsSynthesisTasksResponse`
        """
        http_info = self._list_ops_synthesis_tasks_http_info(request)
        return self._call_api(**http_info)

    def list_ops_synthesis_tasks_invoker(self, request):
        http_info = self._list_ops_synthesis_tasks_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _list_ops_synthesis_tasks_http_info(cls, request):
        http_info = {
            "method": "GET",
            "resource_path": "/v1/ops/datasets-synthesis",
            "request_type": request.__class__.__name__,
            "response_type": "ListOpsSynthesisTasksResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}

        query_params = []
        if 'status' in local_var_params:
            query_params.append(('status', local_var_params['status']))
        if 'name' in local_var_params:
            query_params.append(('name', local_var_params['name']))
        if 'offset' in local_var_params:
            query_params.append(('offset', local_var_params['offset']))
        if 'limit' in local_var_params:
            query_params.append(('limit', local_var_params['limit']))

        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def publish_ops_dataset_version(self, request):
        r"""发布评测集版本

        该接口用于将当前处于草稿状态的数据内容固化，生成一个不可变的历史快照版本，并分配唯一版本ID以确保数据在后续调用中的可追溯性。
        适用场景：
        - 版本固化：在完成评测集条目的增删改等一系列调整后，通过发布版本将当前数据状态锁定。
        - 评测任务关联：为模型评测或训练任务提供一个静态的数据输入源，防止因草稿内容变动导致实验结果不可复现。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for PublishOpsDatasetVersion
        :type request: :class:`huaweicloudsdkagentarts.v1.PublishOpsDatasetVersionRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.PublishOpsDatasetVersionResponse`
        """
        http_info = self._publish_ops_dataset_version_http_info(request)
        return self._call_api(**http_info)

    def publish_ops_dataset_version_invoker(self, request):
        http_info = self._publish_ops_dataset_version_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _publish_ops_dataset_version_http_info(cls, request):
        http_info = {
            "method": "POST",
            "resource_path": "/v1/ops/datasets/{dataset_id}/versions",
            "request_type": request.__class__.__name__,
            "response_type": "PublishOpsDatasetVersionResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'dataset_id' in local_var_params:
            path_params['dataset_id'] = local_var_params['dataset_id']

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if 'body' in local_var_params:
            body = local_var_params['body']
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def show_ops_dataset(self, request):
        r"""获取评测集详情

        该接口用于根据评测集ID获取其完整的元数据配置，包括字段结构定义、基本属性及关联的历史发布版本列表。
        适用场景：
        - 评测配置校验：在启动评估任务前，开发者通过此接口确认评测集的字段是否符合评估任务输入要求。
        - 版本回溯与管理：获取评测集下属的所有版本信息，以便进行版本对比或指定特定版本进行操作。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for ShowOpsDataset
        :type request: :class:`huaweicloudsdkagentarts.v1.ShowOpsDatasetRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.ShowOpsDatasetResponse`
        """
        http_info = self._show_ops_dataset_http_info(request)
        return self._call_api(**http_info)

    def show_ops_dataset_invoker(self, request):
        http_info = self._show_ops_dataset_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _show_ops_dataset_http_info(cls, request):
        http_info = {
            "method": "GET",
            "resource_path": "/v1/ops/datasets/{dataset_id}",
            "request_type": request.__class__.__name__,
            "response_type": "ShowOpsDatasetResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'dataset_id' in local_var_params:
            path_params['dataset_id'] = local_var_params['dataset_id']

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def show_ops_dataset_item(self, request):
        r"""获取评测集条目详情

        该接口用于精确获取评测集中某一行特定数据条目的完整内容，通过评测集ID与条目ID的双重定位。
        适用场景：
        - 单条样本核对：在对模型评测结果产生疑问时，调取对应原始数据条目的全量信息进行比对。
        - 数据编辑回显：在用户进入单条数据编辑界面前，通过此接口加载该条目的当前配置与字段内容。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for ShowOpsDatasetItem
        :type request: :class:`huaweicloudsdkagentarts.v1.ShowOpsDatasetItemRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.ShowOpsDatasetItemResponse`
        """
        http_info = self._show_ops_dataset_item_http_info(request)
        return self._call_api(**http_info)

    def show_ops_dataset_item_invoker(self, request):
        http_info = self._show_ops_dataset_item_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _show_ops_dataset_item_http_info(cls, request):
        http_info = {
            "method": "GET",
            "resource_path": "/v1/ops/datasets/{dataset_id}/items/{item_id}",
            "request_type": request.__class__.__name__,
            "response_type": "ShowOpsDatasetItemResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'dataset_id' in local_var_params:
            path_params['dataset_id'] = local_var_params['dataset_id']
        if 'item_id' in local_var_params:
            path_params['item_id'] = local_var_params['item_id']

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def show_ops_dataset_version(self, request):
        r"""获取评测集版本详情

        该接口用于通过指定版本ID检索特定历史版本的完整元数据，包含发布时的Schema结构快照、数据规模统计及版本属性。
        适用场景：
        - 历史版本对比：核对已发布评测集在特定时间点的字段定义、数据规模和配置参数。
        - 变更差异分析：获取特定版本的结构化快照，以便与当前草稿态或其他历史版本进行元数据维度的对比。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for ShowOpsDatasetVersion
        :type request: :class:`huaweicloudsdkagentarts.v1.ShowOpsDatasetVersionRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.ShowOpsDatasetVersionResponse`
        """
        http_info = self._show_ops_dataset_version_http_info(request)
        return self._call_api(**http_info)

    def show_ops_dataset_version_invoker(self, request):
        http_info = self._show_ops_dataset_version_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _show_ops_dataset_version_http_info(cls, request):
        http_info = {
            "method": "GET",
            "resource_path": "/v1/ops/datasets/{dataset_id}/versions/{version_id}",
            "request_type": request.__class__.__name__,
            "response_type": "ShowOpsDatasetVersionResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'dataset_id' in local_var_params:
            path_params['dataset_id'] = local_var_params['dataset_id']
        if 'version_id' in local_var_params:
            path_params['version_id'] = local_var_params['version_id']

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def show_ops_synthesis_task(self, request):
        r"""查询评测集合成任务详情

        该接口用于通过任务ID检索特定评测集合成任务的完整信息，涵盖任务配置快照、实时执行状态及生成统计。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for ShowOpsSynthesisTask
        :type request: :class:`huaweicloudsdkagentarts.v1.ShowOpsSynthesisTaskRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.ShowOpsSynthesisTaskResponse`
        """
        http_info = self._show_ops_synthesis_task_http_info(request)
        return self._call_api(**http_info)

    def show_ops_synthesis_task_invoker(self, request):
        http_info = self._show_ops_synthesis_task_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _show_ops_synthesis_task_http_info(cls, request):
        http_info = {
            "method": "GET",
            "resource_path": "/v1/ops/datasets-synthesis/{synthesis_id}",
            "request_type": request.__class__.__name__,
            "response_type": "ShowOpsSynthesisTaskResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'synthesis_id' in local_var_params:
            path_params['synthesis_id'] = local_var_params['synthesis_id']

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def update_ops_dataset(self, request):
        r"""修改评测集

        该接口用于更新现有评测集的名称和业务描述等信息，旨在确保资产信息的准确性与时效性，且操作不涉及对Schema字段定义的变更。
        适用场景：
        - 描述完善：在评测集创建后，补充更详细的业务背景、用途说明或标注说明。
        - 名称更改：根据业务需求变更或内部命名规范调整，修改评测集的显示名称。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for UpdateOpsDataset
        :type request: :class:`huaweicloudsdkagentarts.v1.UpdateOpsDatasetRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.UpdateOpsDatasetResponse`
        """
        http_info = self._update_ops_dataset_http_info(request)
        return self._call_api(**http_info)

    def update_ops_dataset_invoker(self, request):
        http_info = self._update_ops_dataset_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _update_ops_dataset_http_info(cls, request):
        http_info = {
            "method": "PUT",
            "resource_path": "/v1/ops/datasets/{dataset_id}",
            "request_type": request.__class__.__name__,
            "response_type": "UpdateOpsDatasetResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'dataset_id' in local_var_params:
            path_params['dataset_id'] = local_var_params['dataset_id']

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if 'body' in local_var_params:
            body = local_var_params['body']
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def update_ops_dataset_item(self, request):
        r"""更新评测集条目

        该接口用于对指定评测集草稿版本中已存在的特定数据行进行修改，确保条目内容符合Schema结构校验。
        适用场景：
        - 样本内容完善：针对多轮对话或复杂数据集，补充缺失的字段信息或优化对话轮次逻辑。
        - 业务数值更新：当底层业务逻辑变化导致原有的评测基准数据失效时，手动更新特定条目的预期输出。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for UpdateOpsDatasetItem
        :type request: :class:`huaweicloudsdkagentarts.v1.UpdateOpsDatasetItemRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.UpdateOpsDatasetItemResponse`
        """
        http_info = self._update_ops_dataset_item_http_info(request)
        return self._call_api(**http_info)

    def update_ops_dataset_item_invoker(self, request):
        http_info = self._update_ops_dataset_item_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _update_ops_dataset_item_http_info(cls, request):
        http_info = {
            "method": "PUT",
            "resource_path": "/v1/ops/datasets/{dataset_id}/items/{item_id}",
            "request_type": request.__class__.__name__,
            "response_type": "UpdateOpsDatasetItemResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'dataset_id' in local_var_params:
            path_params['dataset_id'] = local_var_params['dataset_id']
        if 'item_id' in local_var_params:
            path_params['item_id'] = local_var_params['item_id']

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if 'body' in local_var_params:
            body = local_var_params['body']
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def update_ops_synthesis_task(self, request):
        r"""更新评测集合成任务状态

        该接口用于对指定的评测集合成任务执行生命周期状态控制，支持触发任务启动或手动中止执行。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for UpdateOpsSynthesisTask
        :type request: :class:`huaweicloudsdkagentarts.v1.UpdateOpsSynthesisTaskRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.UpdateOpsSynthesisTaskResponse`
        """
        http_info = self._update_ops_synthesis_task_http_info(request)
        return self._call_api(**http_info)

    def update_ops_synthesis_task_invoker(self, request):
        http_info = self._update_ops_synthesis_task_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _update_ops_synthesis_task_http_info(cls, request):
        http_info = {
            "method": "PUT",
            "resource_path": "/v1/ops/datasets-synthesis/{synthesis_id}",
            "request_type": request.__class__.__name__,
            "response_type": "UpdateOpsSynthesisTaskResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'synthesis_id' in local_var_params:
            path_params['synthesis_id'] = local_var_params['synthesis_id']

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if 'body' in local_var_params:
            body = local_var_params['body']
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def list_ops_evaluation_models(self, request):
        r"""获取模型信息

        该接口用于获取系统中所有可用的基础大模型及微调模型的详细列表，涵盖模型能力类型、状态及访问参数。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for ListOpsEvaluationModels
        :type request: :class:`huaweicloudsdkagentarts.v1.ListOpsEvaluationModelsRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.ListOpsEvaluationModelsResponse`
        """
        http_info = self._list_ops_evaluation_models_http_info(request)
        return self._call_api(**http_info)

    def list_ops_evaluation_models_invoker(self, request):
        http_info = self._list_ops_evaluation_models_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _list_ops_evaluation_models_http_info(cls, request):
        http_info = {
            "method": "GET",
            "resource_path": "/v1/ops/evaluation-models",
            "request_type": request.__class__.__name__,
            "response_type": "ListOpsEvaluationModelsResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def show_ops_evaluation_model(self, request):
        r"""获取单个模型信息

        该接口用于通过模型ID获取特定大模型的详细元数据，包含其技术规格、版本信息、支持的协议能力及服务终点。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for ShowOpsEvaluationModel
        :type request: :class:`huaweicloudsdkagentarts.v1.ShowOpsEvaluationModelRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.ShowOpsEvaluationModelResponse`
        """
        http_info = self._show_ops_evaluation_model_http_info(request)
        return self._call_api(**http_info)

    def show_ops_evaluation_model_invoker(self, request):
        http_info = self._show_ops_evaluation_model_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _show_ops_evaluation_model_http_info(cls, request):
        http_info = {
            "method": "GET",
            "resource_path": "/v1/ops/evaluation-models/{model_id}",
            "request_type": request.__class__.__name__,
            "response_type": "ShowOpsEvaluationModelResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'model_id' in local_var_params:
            path_params['model_id'] = local_var_params['model_id']

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def batch_create_ops_dataset_tags(self, request):
        r"""批量创建数据集TMS标签

        该接口用于批量创建指定数据集的TMS标签。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for BatchCreateOpsDatasetTags
        :type request: :class:`huaweicloudsdkagentarts.v1.BatchCreateOpsDatasetTagsRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.BatchCreateOpsDatasetTagsResponse`
        """
        http_info = self._batch_create_ops_dataset_tags_http_info(request)
        return self._call_api(**http_info)

    def batch_create_ops_dataset_tags_invoker(self, request):
        http_info = self._batch_create_ops_dataset_tags_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _batch_create_ops_dataset_tags_http_info(cls, request):
        http_info = {
            "method": "POST",
            "resource_path": "/v1/datasets/{dataset_id}/tags/create",
            "request_type": request.__class__.__name__,
            "response_type": "BatchCreateOpsDatasetTagsResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'dataset_id' in local_var_params:
            path_params['dataset_id'] = local_var_params['dataset_id']

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if 'body' in local_var_params:
            body = local_var_params['body']
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def batch_create_ops_evaluation_task_tags(self, request):
        r"""批量创建评估任务TMS标签

        该接口用于批量创建指定评估任务的TMS标签。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for BatchCreateOpsEvaluationTaskTags
        :type request: :class:`huaweicloudsdkagentarts.v1.BatchCreateOpsEvaluationTaskTagsRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.BatchCreateOpsEvaluationTaskTagsResponse`
        """
        http_info = self._batch_create_ops_evaluation_task_tags_http_info(request)
        return self._call_api(**http_info)

    def batch_create_ops_evaluation_task_tags_invoker(self, request):
        http_info = self._batch_create_ops_evaluation_task_tags_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _batch_create_ops_evaluation_task_tags_http_info(cls, request):
        http_info = {
            "method": "POST",
            "resource_path": "/v1/evaluation-tasks/{task_id}/tags/create",
            "request_type": request.__class__.__name__,
            "response_type": "BatchCreateOpsEvaluationTaskTagsResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'task_id' in local_var_params:
            path_params['task_id'] = local_var_params['task_id']

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if 'body' in local_var_params:
            body = local_var_params['body']
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def batch_create_ops_evaluator_tags(self, request):
        r"""批量创建评估器TMS标签

        该接口用于批量创建指定评估器的TMS标签。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for BatchCreateOpsEvaluatorTags
        :type request: :class:`huaweicloudsdkagentarts.v1.BatchCreateOpsEvaluatorTagsRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.BatchCreateOpsEvaluatorTagsResponse`
        """
        http_info = self._batch_create_ops_evaluator_tags_http_info(request)
        return self._call_api(**http_info)

    def batch_create_ops_evaluator_tags_invoker(self, request):
        http_info = self._batch_create_ops_evaluator_tags_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _batch_create_ops_evaluator_tags_http_info(cls, request):
        http_info = {
            "method": "POST",
            "resource_path": "/v1/evaluators/{evaluator_id}/tags/create",
            "request_type": request.__class__.__name__,
            "response_type": "BatchCreateOpsEvaluatorTagsResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'evaluator_id' in local_var_params:
            path_params['evaluator_id'] = local_var_params['evaluator_id']

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if 'body' in local_var_params:
            body = local_var_params['body']
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def batch_delete_ops_dataset_tags(self, request):
        r"""批量删除数据集TMS标签

        该接口用于批量删除指定数据集的TMS标签。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for BatchDeleteOpsDatasetTags
        :type request: :class:`huaweicloudsdkagentarts.v1.BatchDeleteOpsDatasetTagsRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.BatchDeleteOpsDatasetTagsResponse`
        """
        http_info = self._batch_delete_ops_dataset_tags_http_info(request)
        return self._call_api(**http_info)

    def batch_delete_ops_dataset_tags_invoker(self, request):
        http_info = self._batch_delete_ops_dataset_tags_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _batch_delete_ops_dataset_tags_http_info(cls, request):
        http_info = {
            "method": "POST",
            "resource_path": "/v1/datasets/{dataset_id}/tags/delete",
            "request_type": request.__class__.__name__,
            "response_type": "BatchDeleteOpsDatasetTagsResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'dataset_id' in local_var_params:
            path_params['dataset_id'] = local_var_params['dataset_id']

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if 'body' in local_var_params:
            body = local_var_params['body']
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def batch_delete_ops_evaluation_task_tags(self, request):
        r"""批量删除评估任务TMS标签

        该接口用于批量删除指定评估任务的TMS标签。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for BatchDeleteOpsEvaluationTaskTags
        :type request: :class:`huaweicloudsdkagentarts.v1.BatchDeleteOpsEvaluationTaskTagsRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.BatchDeleteOpsEvaluationTaskTagsResponse`
        """
        http_info = self._batch_delete_ops_evaluation_task_tags_http_info(request)
        return self._call_api(**http_info)

    def batch_delete_ops_evaluation_task_tags_invoker(self, request):
        http_info = self._batch_delete_ops_evaluation_task_tags_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _batch_delete_ops_evaluation_task_tags_http_info(cls, request):
        http_info = {
            "method": "POST",
            "resource_path": "/v1/evaluation-tasks/{task_id}/tags/delete",
            "request_type": request.__class__.__name__,
            "response_type": "BatchDeleteOpsEvaluationTaskTagsResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'task_id' in local_var_params:
            path_params['task_id'] = local_var_params['task_id']

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if 'body' in local_var_params:
            body = local_var_params['body']
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def batch_delete_ops_evaluator_tags(self, request):
        r"""批量删除评估器TMS标签

        该接口用于批量删除指定评估器的TMS标签。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for BatchDeleteOpsEvaluatorTags
        :type request: :class:`huaweicloudsdkagentarts.v1.BatchDeleteOpsEvaluatorTagsRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.BatchDeleteOpsEvaluatorTagsResponse`
        """
        http_info = self._batch_delete_ops_evaluator_tags_http_info(request)
        return self._call_api(**http_info)

    def batch_delete_ops_evaluator_tags_invoker(self, request):
        http_info = self._batch_delete_ops_evaluator_tags_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _batch_delete_ops_evaluator_tags_http_info(cls, request):
        http_info = {
            "method": "POST",
            "resource_path": "/v1/evaluators/{evaluator_id}/tags/delete",
            "request_type": request.__class__.__name__,
            "response_type": "BatchDeleteOpsEvaluatorTagsResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'evaluator_id' in local_var_params:
            path_params['evaluator_id'] = local_var_params['evaluator_id']

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if 'body' in local_var_params:
            body = local_var_params['body']
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def list_all_ops_dataset_tms_tags(self, request):
        r"""查询账号下所有数据集TMS标签

        该接口用于查询账号下所有数据集的TMS标签列表，支持分页查询。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for ListAllOpsDatasetTmsTags
        :type request: :class:`huaweicloudsdkagentarts.v1.ListAllOpsDatasetTmsTagsRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.ListAllOpsDatasetTmsTagsResponse`
        """
        http_info = self._list_all_ops_dataset_tms_tags_http_info(request)
        return self._call_api(**http_info)

    def list_all_ops_dataset_tms_tags_invoker(self, request):
        http_info = self._list_all_ops_dataset_tms_tags_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _list_all_ops_dataset_tms_tags_http_info(cls, request):
        http_info = {
            "method": "GET",
            "resource_path": "/v1/datasets/tags",
            "request_type": request.__class__.__name__,
            "response_type": "ListAllOpsDatasetTmsTagsResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}

        query_params = []
        if 'limit' in local_var_params:
            query_params.append(('limit', local_var_params['limit']))
        if 'offset' in local_var_params:
            query_params.append(('offset', local_var_params['offset']))

        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def list_all_ops_evaluation_task_tms_tags(self, request):
        r"""查询账号下所有评估任务TMS标签

        该接口用于查询账号下所有评估任务的TMS标签列表，支持分页查询。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for ListAllOpsEvaluationTaskTmsTags
        :type request: :class:`huaweicloudsdkagentarts.v1.ListAllOpsEvaluationTaskTmsTagsRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.ListAllOpsEvaluationTaskTmsTagsResponse`
        """
        http_info = self._list_all_ops_evaluation_task_tms_tags_http_info(request)
        return self._call_api(**http_info)

    def list_all_ops_evaluation_task_tms_tags_invoker(self, request):
        http_info = self._list_all_ops_evaluation_task_tms_tags_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _list_all_ops_evaluation_task_tms_tags_http_info(cls, request):
        http_info = {
            "method": "GET",
            "resource_path": "/v1/evaluation-tasks/tags",
            "request_type": request.__class__.__name__,
            "response_type": "ListAllOpsEvaluationTaskTmsTagsResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}

        query_params = []
        if 'limit' in local_var_params:
            query_params.append(('limit', local_var_params['limit']))
        if 'offset' in local_var_params:
            query_params.append(('offset', local_var_params['offset']))

        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def list_all_ops_evaluator_tms_tags(self, request):
        r"""查询账号下所有评估器TMS标签

        该接口用于查询账号下所有评估器的TMS标签列表，支持分页查询。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for ListAllOpsEvaluatorTmsTags
        :type request: :class:`huaweicloudsdkagentarts.v1.ListAllOpsEvaluatorTmsTagsRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.ListAllOpsEvaluatorTmsTagsResponse`
        """
        http_info = self._list_all_ops_evaluator_tms_tags_http_info(request)
        return self._call_api(**http_info)

    def list_all_ops_evaluator_tms_tags_invoker(self, request):
        http_info = self._list_all_ops_evaluator_tms_tags_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _list_all_ops_evaluator_tms_tags_http_info(cls, request):
        http_info = {
            "method": "GET",
            "resource_path": "/v1/evaluators/tags",
            "request_type": request.__class__.__name__,
            "response_type": "ListAllOpsEvaluatorTmsTagsResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}

        query_params = []
        if 'limit' in local_var_params:
            query_params.append(('limit', local_var_params['limit']))
        if 'offset' in local_var_params:
            query_params.append(('offset', local_var_params['offset']))

        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def list_ops_dataset_tags(self, request):
        r"""查询数据集TMS标签列表

        该接口用于查询指定数据集的TMS标签列表。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for ListOpsDatasetTags
        :type request: :class:`huaweicloudsdkagentarts.v1.ListOpsDatasetTagsRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.ListOpsDatasetTagsResponse`
        """
        http_info = self._list_ops_dataset_tags_http_info(request)
        return self._call_api(**http_info)

    def list_ops_dataset_tags_invoker(self, request):
        http_info = self._list_ops_dataset_tags_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _list_ops_dataset_tags_http_info(cls, request):
        http_info = {
            "method": "GET",
            "resource_path": "/v1/datasets/{dataset_id}/tags",
            "request_type": request.__class__.__name__,
            "response_type": "ListOpsDatasetTagsResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'dataset_id' in local_var_params:
            path_params['dataset_id'] = local_var_params['dataset_id']

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def list_ops_datasets_by_tags(self, request):
        r"""根据标签过滤查询数据集资源实例

        该接口用于根据标签过滤查询数据集资源实例列表，支持分页查询。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for ListOpsDatasetsByTags
        :type request: :class:`huaweicloudsdkagentarts.v1.ListOpsDatasetsByTagsRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.ListOpsDatasetsByTagsResponse`
        """
        http_info = self._list_ops_datasets_by_tags_http_info(request)
        return self._call_api(**http_info)

    def list_ops_datasets_by_tags_invoker(self, request):
        http_info = self._list_ops_datasets_by_tags_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _list_ops_datasets_by_tags_http_info(cls, request):
        http_info = {
            "method": "POST",
            "resource_path": "/v1/datasets/resource-instances/filter",
            "request_type": request.__class__.__name__,
            "response_type": "ListOpsDatasetsByTagsResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if 'body' in local_var_params:
            body = local_var_params['body']
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def list_ops_evaluation_task_tags(self, request):
        r"""查询评估任务TMS标签列表

        该接口用于查询指定评估任务的TMS标签列表。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for ListOpsEvaluationTaskTags
        :type request: :class:`huaweicloudsdkagentarts.v1.ListOpsEvaluationTaskTagsRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.ListOpsEvaluationTaskTagsResponse`
        """
        http_info = self._list_ops_evaluation_task_tags_http_info(request)
        return self._call_api(**http_info)

    def list_ops_evaluation_task_tags_invoker(self, request):
        http_info = self._list_ops_evaluation_task_tags_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _list_ops_evaluation_task_tags_http_info(cls, request):
        http_info = {
            "method": "GET",
            "resource_path": "/v1/evaluation-tasks/{task_id}/tags",
            "request_type": request.__class__.__name__,
            "response_type": "ListOpsEvaluationTaskTagsResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'task_id' in local_var_params:
            path_params['task_id'] = local_var_params['task_id']

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def list_ops_evaluation_tasks_by_tags(self, request):
        r"""根据标签过滤查询评估任务资源实例

        该接口用于根据标签过滤查询评估任务资源实例列表，支持分页查询。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for ListOpsEvaluationTasksByTags
        :type request: :class:`huaweicloudsdkagentarts.v1.ListOpsEvaluationTasksByTagsRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.ListOpsEvaluationTasksByTagsResponse`
        """
        http_info = self._list_ops_evaluation_tasks_by_tags_http_info(request)
        return self._call_api(**http_info)

    def list_ops_evaluation_tasks_by_tags_invoker(self, request):
        http_info = self._list_ops_evaluation_tasks_by_tags_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _list_ops_evaluation_tasks_by_tags_http_info(cls, request):
        http_info = {
            "method": "POST",
            "resource_path": "/v1/evaluation-tasks/resource-instances/filter",
            "request_type": request.__class__.__name__,
            "response_type": "ListOpsEvaluationTasksByTagsResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if 'body' in local_var_params:
            body = local_var_params['body']
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def list_ops_evaluator_tags(self, request):
        r"""查询评估器TMS标签列表

        该接口用于查询指定评估器的TMS标签列表。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for ListOpsEvaluatorTags
        :type request: :class:`huaweicloudsdkagentarts.v1.ListOpsEvaluatorTagsRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.ListOpsEvaluatorTagsResponse`
        """
        http_info = self._list_ops_evaluator_tags_http_info(request)
        return self._call_api(**http_info)

    def list_ops_evaluator_tags_invoker(self, request):
        http_info = self._list_ops_evaluator_tags_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _list_ops_evaluator_tags_http_info(cls, request):
        http_info = {
            "method": "GET",
            "resource_path": "/v1/evaluators/{evaluator_id}/tags",
            "request_type": request.__class__.__name__,
            "response_type": "ListOpsEvaluatorTagsResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'evaluator_id' in local_var_params:
            path_params['evaluator_id'] = local_var_params['evaluator_id']

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def list_ops_evaluators_by_tags(self, request):
        r"""根据标签过滤查询评估器资源实例

        该接口用于根据标签过滤查询评估器资源实例列表，支持分页查询。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for ListOpsEvaluatorsByTags
        :type request: :class:`huaweicloudsdkagentarts.v1.ListOpsEvaluatorsByTagsRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.ListOpsEvaluatorsByTagsResponse`
        """
        http_info = self._list_ops_evaluators_by_tags_http_info(request)
        return self._call_api(**http_info)

    def list_ops_evaluators_by_tags_invoker(self, request):
        http_info = self._list_ops_evaluators_by_tags_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _list_ops_evaluators_by_tags_http_info(cls, request):
        http_info = {
            "method": "POST",
            "resource_path": "/v1/evaluators/resource-instances/filter",
            "request_type": request.__class__.__name__,
            "response_type": "ListOpsEvaluatorsByTagsResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if 'body' in local_var_params:
            body = local_var_params['body']
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def show_ops_dataset_nums_by_tags(self, request):
        r"""根据标签统计数据集资源实例数量

        该接口用于根据标签统计数据集资源实例数量。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for ShowOpsDatasetNumsByTags
        :type request: :class:`huaweicloudsdkagentarts.v1.ShowOpsDatasetNumsByTagsRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.ShowOpsDatasetNumsByTagsResponse`
        """
        http_info = self._show_ops_dataset_nums_by_tags_http_info(request)
        return self._call_api(**http_info)

    def show_ops_dataset_nums_by_tags_invoker(self, request):
        http_info = self._show_ops_dataset_nums_by_tags_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _show_ops_dataset_nums_by_tags_http_info(cls, request):
        http_info = {
            "method": "POST",
            "resource_path": "/v1/datasets/resource-instances/count",
            "request_type": request.__class__.__name__,
            "response_type": "ShowOpsDatasetNumsByTagsResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if 'body' in local_var_params:
            body = local_var_params['body']
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def show_ops_evaluation_task_nums_by_tags(self, request):
        r"""根据标签统计评估任务资源实例数量

        该接口用于根据标签统计评估任务资源实例数量。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for ShowOpsEvaluationTaskNumsByTags
        :type request: :class:`huaweicloudsdkagentarts.v1.ShowOpsEvaluationTaskNumsByTagsRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.ShowOpsEvaluationTaskNumsByTagsResponse`
        """
        http_info = self._show_ops_evaluation_task_nums_by_tags_http_info(request)
        return self._call_api(**http_info)

    def show_ops_evaluation_task_nums_by_tags_invoker(self, request):
        http_info = self._show_ops_evaluation_task_nums_by_tags_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _show_ops_evaluation_task_nums_by_tags_http_info(cls, request):
        http_info = {
            "method": "POST",
            "resource_path": "/v1/evaluation-tasks/resource-instances/count",
            "request_type": request.__class__.__name__,
            "response_type": "ShowOpsEvaluationTaskNumsByTagsResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if 'body' in local_var_params:
            body = local_var_params['body']
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def show_ops_evaluator_nums_by_tags(self, request):
        r"""根据标签统计评估器资源实例数量

        该接口用于根据标签统计评估器资源实例数量。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for ShowOpsEvaluatorNumsByTags
        :type request: :class:`huaweicloudsdkagentarts.v1.ShowOpsEvaluatorNumsByTagsRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.ShowOpsEvaluatorNumsByTagsResponse`
        """
        http_info = self._show_ops_evaluator_nums_by_tags_http_info(request)
        return self._call_api(**http_info)

    def show_ops_evaluator_nums_by_tags_invoker(self, request):
        http_info = self._show_ops_evaluator_nums_by_tags_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _show_ops_evaluator_nums_by_tags_http_info(cls, request):
        http_info = {
            "method": "POST",
            "resource_path": "/v1/evaluators/resource-instances/count",
            "request_type": request.__class__.__name__,
            "response_type": "ShowOpsEvaluatorNumsByTagsResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if 'body' in local_var_params:
            body = local_var_params['body']
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def batch_delete_ops_evaluator(self, request):
        r"""批量删除评估器

        该接口用于通过评估器ID列表批量移除不再使用的评估工具定义，
        适用场景：
        - 冗余清理：定期移除测试阶段产生的临时评估器或已过时的评价准则，保持评估器仓库的整洁。
        - 评价体系更迭：当业务评测标准发生重大调整，需要彻底废弃并清理旧版评估逻辑时使用。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for BatchDeleteOpsEvaluator
        :type request: :class:`huaweicloudsdkagentarts.v1.BatchDeleteOpsEvaluatorRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.BatchDeleteOpsEvaluatorResponse`
        """
        http_info = self._batch_delete_ops_evaluator_http_info(request)
        return self._call_api(**http_info)

    def batch_delete_ops_evaluator_invoker(self, request):
        http_info = self._batch_delete_ops_evaluator_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _batch_delete_ops_evaluator_http_info(cls, request):
        http_info = {
            "method": "DELETE",
            "resource_path": "/v1/ops/evaluators",
            "request_type": request.__class__.__name__,
            "response_type": "BatchDeleteOpsEvaluatorResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if 'body' in local_var_params:
            body = local_var_params['body']
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def create_ops_evaluator(self, request):
        r"""新建评估器

        该接口用于在系统中注册并创建一个新的评估器（Evaluator），通过定义具体的评估逻辑、判分准则及参数配置，为模型输出的质量度量提供标准化工具。
        适用场景：
        - 自定义评价体系构建：针对特定业务领域（如法律、医疗），创建符合行业规范的判分插件或规则脚本。
        - 评测流程标准化：预设通用的评估模板（如准确率、相关性、毒性检测），实现多模型间的横向对比。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for CreateOpsEvaluator
        :type request: :class:`huaweicloudsdkagentarts.v1.CreateOpsEvaluatorRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.CreateOpsEvaluatorResponse`
        """
        http_info = self._create_ops_evaluator_http_info(request)
        return self._call_api(**http_info)

    def create_ops_evaluator_invoker(self, request):
        http_info = self._create_ops_evaluator_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _create_ops_evaluator_http_info(cls, request):
        http_info = {
            "method": "POST",
            "resource_path": "/v1/ops/evaluators",
            "request_type": request.__class__.__name__,
            "response_type": "CreateOpsEvaluatorResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if 'body' in local_var_params:
            body = local_var_params['body']
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def debug_ops_evaluator(self, request):
        r"""评估器调试

        该接口用于对评估器的判分逻辑进行实时调试，通过输入样例数据验证评估器的解析能力、Prompt 效果及评分准确性。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for DebugOpsEvaluator
        :type request: :class:`huaweicloudsdkagentarts.v1.DebugOpsEvaluatorRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.DebugOpsEvaluatorResponse`
        """
        http_info = self._debug_ops_evaluator_http_info(request)
        return self._call_api(**http_info)

    def debug_ops_evaluator_invoker(self, request):
        http_info = self._debug_ops_evaluator_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _debug_ops_evaluator_http_info(cls, request):
        http_info = {
            "method": "POST",
            "resource_path": "/v1/ops/evaluators/debug",
            "request_type": request.__class__.__name__,
            "response_type": "DebugOpsEvaluatorResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if 'body' in local_var_params:
            body = local_var_params['body']
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def delete_ops_evaluator(self, request):
        r"""删除单个评估器

        该接口用于通过指定的评估器ID删除对应的评估工具定义，是从系统资产库中彻底移除单条评测标准的不可逆操作。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for DeleteOpsEvaluator
        :type request: :class:`huaweicloudsdkagentarts.v1.DeleteOpsEvaluatorRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.DeleteOpsEvaluatorResponse`
        """
        http_info = self._delete_ops_evaluator_http_info(request)
        return self._call_api(**http_info)

    def delete_ops_evaluator_invoker(self, request):
        http_info = self._delete_ops_evaluator_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _delete_ops_evaluator_http_info(cls, request):
        http_info = {
            "method": "DELETE",
            "resource_path": "/v1/ops/evaluators/{evaluator_id}",
            "request_type": request.__class__.__name__,
            "response_type": "DeleteOpsEvaluatorResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'evaluator_id' in local_var_params:
            path_params['evaluator_id'] = local_var_params['evaluator_id']

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def delete_ops_evaluator_version(self, request):
        r"""删除评估器特定版本

        该接口用于从指定评估器的版本序列中永久移除特定的历史快照。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for DeleteOpsEvaluatorVersion
        :type request: :class:`huaweicloudsdkagentarts.v1.DeleteOpsEvaluatorVersionRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.DeleteOpsEvaluatorVersionResponse`
        """
        http_info = self._delete_ops_evaluator_version_http_info(request)
        return self._call_api(**http_info)

    def delete_ops_evaluator_version_invoker(self, request):
        http_info = self._delete_ops_evaluator_version_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _delete_ops_evaluator_version_http_info(cls, request):
        http_info = {
            "method": "DELETE",
            "resource_path": "/v1/ops/evaluators/{evaluator_id}/versions/{version_id}",
            "request_type": request.__class__.__name__,
            "response_type": "DeleteOpsEvaluatorVersionResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'evaluator_id' in local_var_params:
            path_params['evaluator_id'] = local_var_params['evaluator_id']
        if 'version_id' in local_var_params:
            path_params['version_id'] = local_var_params['version_id']

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def generate_ops_evaluator_evaluation_steps(self, request):
        r"""智能生成G-Eval评估步骤

        该接口用于根据用户提供的规则描述(criteria)，利用大模型自动生成结构化的评估步骤。
        通过自适应的方式降低用户编写评估提示词的门槛，提升评估器配置效率。
        
        **约束限制：**
        - criteria长度必须在1到20000之间。
        - criteria必须包含{{}}格式的变量。
        - 变量需用双大括号包裹。
        
        **典型应用场景：**
        用户在创建自定义评估器时，只需输入自然语言描述的规则描述，系统即可自动生成规范的评估步骤。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for GenerateOpsEvaluatorEvaluationSteps
        :type request: :class:`huaweicloudsdkagentarts.v1.GenerateOpsEvaluatorEvaluationStepsRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.GenerateOpsEvaluatorEvaluationStepsResponse`
        """
        http_info = self._generate_ops_evaluator_evaluation_steps_http_info(request)
        return self._call_api(**http_info)

    def generate_ops_evaluator_evaluation_steps_invoker(self, request):
        http_info = self._generate_ops_evaluator_evaluation_steps_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _generate_ops_evaluator_evaluation_steps_http_info(cls, request):
        http_info = {
            "method": "POST",
            "resource_path": "/v1/ops/evaluators/evaluation-steps/generate",
            "request_type": request.__class__.__name__,
            "response_type": "GenerateOpsEvaluatorEvaluationStepsResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if 'body' in local_var_params:
            body = local_var_params['body']
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def invoke_ops_fine_grained_evaluation(self, request):
        r"""细粒度评估

        该接口提供细粒度评估能力，基于评估器维度，无需预先创建评测集和评估任务，只需指定评估器并传入待评估数据即可完成评估，评估结果通过流式（SSE）或非流式方式返回。
        
        适用场景：
        - 场景1（dataset）：对已有的输入输出数据进行评估评分。
        - 场景2（agent）：传入输入调用智能体获取输出后进行评估。
        - 场景3（trace）：传入TraceId，从可观测子服务获取trace数据后进行评估。
        
        与现有评估任务流程的区别：
        - 无需创建评测集，数据直接在请求中传入。
        - 无需创建评估任务，即发即评。
        - 评估结果默认不持久化，仅在响应中返回。
        - 支持SSE流式返回，评估过程中实时推送结果。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for InvokeOpsFineGrainedEvaluation
        :type request: :class:`huaweicloudsdkagentarts.v1.InvokeOpsFineGrainedEvaluationRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.InvokeOpsFineGrainedEvaluationResponse`
        """
        http_info = self._invoke_ops_fine_grained_evaluation_http_info(request)
        return self._call_api(**http_info)

    def invoke_ops_fine_grained_evaluation_invoker(self, request):
        http_info = self._invoke_ops_fine_grained_evaluation_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _invoke_ops_fine_grained_evaluation_http_info(cls, request):
        http_info = {
            "method": "POST",
            "resource_path": "/v1/ops/evaluators/{evaluator_id}/evaluations",
            "request_type": request.__class__.__name__,
            "response_type": "InvokeOpsFineGrainedEvaluationResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'evaluator_id' in local_var_params:
            path_params['evaluator_id'] = local_var_params['evaluator_id']

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if 'body' in local_var_params:
            body = local_var_params['body']
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def list_ops_evaluator_filter_options(self, request):
        r"""获取评估器筛选选项列表

        该接口用于获取评估器列表页面可用的筛选维度及其枚举值。
        前端通过此接口动态渲染筛选下拉框，帮助用户快速定位所需的评估器。
        
        **返回的筛选项包括：**
        - evaluator_type: 评估器类型（模型判定/代码判定/自适应判定）
        - turn_type: 对话轮次类型（单轮/多轮）
        - evaluator_content_type: 内容类型（文本/轨迹）
        - evaluator_objective_type: 评估目标类型（任务完成/输出质量/安全/工具调用/轨迹质量）
        
        **典型应用场景：**
        用户在评估器列表页面选择筛选条件时，前端调用此接口获取可选的筛选项。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for ListOpsEvaluatorFilterOptions
        :type request: :class:`huaweicloudsdkagentarts.v1.ListOpsEvaluatorFilterOptionsRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.ListOpsEvaluatorFilterOptionsResponse`
        """
        http_info = self._list_ops_evaluator_filter_options_http_info(request)
        return self._call_api(**http_info)

    def list_ops_evaluator_filter_options_invoker(self, request):
        http_info = self._list_ops_evaluator_filter_options_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _list_ops_evaluator_filter_options_http_info(cls, request):
        http_info = {
            "method": "GET",
            "resource_path": "/v1/ops/evaluator-filter-options",
            "request_type": request.__class__.__name__,
            "response_type": "ListOpsEvaluatorFilterOptionsResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def list_ops_evaluator_versions(self, request):
        r"""获取评估器所有版本信息

        该接口用于查询指定评估器下所有已发布的历史版本列表，提供各版本的发布时间、逻辑快照及版本状态。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for ListOpsEvaluatorVersions
        :type request: :class:`huaweicloudsdkagentarts.v1.ListOpsEvaluatorVersionsRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.ListOpsEvaluatorVersionsResponse`
        """
        http_info = self._list_ops_evaluator_versions_http_info(request)
        return self._call_api(**http_info)

    def list_ops_evaluator_versions_invoker(self, request):
        http_info = self._list_ops_evaluator_versions_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _list_ops_evaluator_versions_http_info(cls, request):
        http_info = {
            "method": "GET",
            "resource_path": "/v1/ops/evaluators/{evaluator_id}/versions",
            "request_type": request.__class__.__name__,
            "response_type": "ListOpsEvaluatorVersionsResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'evaluator_id' in local_var_params:
            path_params['evaluator_id'] = local_var_params['evaluator_id']

        query_params = []
        if 'offset' in local_var_params:
            query_params.append(('offset', local_var_params['offset']))
        if 'limit' in local_var_params:
            query_params.append(('limit', local_var_params['limit']))

        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def list_ops_evaluators(self, request):
        r"""获取评估器信息列表

        该接口用于分页查询当前租户下所有已注册的评估器信息，支持按名称、类型或创建时间进行过滤评估器。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for ListOpsEvaluators
        :type request: :class:`huaweicloudsdkagentarts.v1.ListOpsEvaluatorsRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.ListOpsEvaluatorsResponse`
        """
        http_info = self._list_ops_evaluators_http_info(request)
        return self._call_api(**http_info)

    def list_ops_evaluators_invoker(self, request):
        http_info = self._list_ops_evaluators_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _list_ops_evaluators_http_info(cls, request):
        http_info = {
            "method": "POST",
            "resource_path": "/v1/ops/evaluators/list",
            "request_type": request.__class__.__name__,
            "response_type": "ListOpsEvaluatorsResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if 'body' in local_var_params:
            body = local_var_params['body']
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def publish_ops_evaluator_version(self, request):
        r"""发布评估器新版本

        该接口用于为指定的评估器创建并发布一个全新的快照版本，通过固化当前的判分逻辑与参数配置，实现评测标准的版本化管理与历史可追溯。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for PublishOpsEvaluatorVersion
        :type request: :class:`huaweicloudsdkagentarts.v1.PublishOpsEvaluatorVersionRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.PublishOpsEvaluatorVersionResponse`
        """
        http_info = self._publish_ops_evaluator_version_http_info(request)
        return self._call_api(**http_info)

    def publish_ops_evaluator_version_invoker(self, request):
        http_info = self._publish_ops_evaluator_version_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _publish_ops_evaluator_version_http_info(cls, request):
        http_info = {
            "method": "POST",
            "resource_path": "/v1/ops/evaluators/{evaluator_id}/versions",
            "request_type": request.__class__.__name__,
            "response_type": "PublishOpsEvaluatorVersionResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'evaluator_id' in local_var_params:
            path_params['evaluator_id'] = local_var_params['evaluator_id']

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if 'body' in local_var_params:
            body = local_var_params['body']
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def show_ops_evaluator(self, request):
        r"""获取评估器信息

        该接口用于通过指定的评估器ID检索其完整定义信息，包括判分逻辑、参数配置、关联模型及元数据详情，是核对特定评测标准执行细节的核心入口。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for ShowOpsEvaluator
        :type request: :class:`huaweicloudsdkagentarts.v1.ShowOpsEvaluatorRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.ShowOpsEvaluatorResponse`
        """
        http_info = self._show_ops_evaluator_http_info(request)
        return self._call_api(**http_info)

    def show_ops_evaluator_invoker(self, request):
        http_info = self._show_ops_evaluator_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _show_ops_evaluator_http_info(cls, request):
        http_info = {
            "method": "GET",
            "resource_path": "/v1/ops/evaluators/{evaluator_id}",
            "request_type": request.__class__.__name__,
            "response_type": "ShowOpsEvaluatorResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'evaluator_id' in local_var_params:
            path_params['evaluator_id'] = local_var_params['evaluator_id']

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def show_ops_evaluator_version(self, request):
        r"""获取评估器单个版本信息

        该接口用于通过评估器ID与版本ID获取特定版本的详细快照信息，包括该版本固化的判分逻辑、Prompt 模板、参数权重及生效配置。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for ShowOpsEvaluatorVersion
        :type request: :class:`huaweicloudsdkagentarts.v1.ShowOpsEvaluatorVersionRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.ShowOpsEvaluatorVersionResponse`
        """
        http_info = self._show_ops_evaluator_version_http_info(request)
        return self._call_api(**http_info)

    def show_ops_evaluator_version_invoker(self, request):
        http_info = self._show_ops_evaluator_version_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _show_ops_evaluator_version_http_info(cls, request):
        http_info = {
            "method": "GET",
            "resource_path": "/v1/ops/evaluators/{evaluator_id}/versions/{version_id}",
            "request_type": request.__class__.__name__,
            "response_type": "ShowOpsEvaluatorVersionResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'evaluator_id' in local_var_params:
            path_params['evaluator_id'] = local_var_params['evaluator_id']
        if 'version_id' in local_var_params:
            path_params['version_id'] = local_var_params['version_id']

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def list_ops_evaluator_templates(self, request):
        r"""获取评估器模板列表

        该接口用于获取系统中的所有评估器模板信息列表，支持分页查询和条件筛选，适用于需要查看和管理评估器模板的场景。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for ListOpsEvaluatorTemplates
        :type request: :class:`huaweicloudsdkagentarts.v1.ListOpsEvaluatorTemplatesRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.ListOpsEvaluatorTemplatesResponse`
        """
        http_info = self._list_ops_evaluator_templates_http_info(request)
        return self._call_api(**http_info)

    def list_ops_evaluator_templates_invoker(self, request):
        http_info = self._list_ops_evaluator_templates_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _list_ops_evaluator_templates_http_info(cls, request):
        http_info = {
            "method": "POST",
            "resource_path": "/v1/ops/evaluator-templates/list",
            "request_type": request.__class__.__name__,
            "response_type": "ListOpsEvaluatorTemplatesResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if 'body' in local_var_params:
            body = local_var_params['body']
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def show_ops_evaluator_template(self, request):
        r"""获取评估器模板

        该接口用于根据模板ID获取特定评估器模板的详细信息，支持查询模板的完整配置和使用说明，适用于需要深入了解特定模板配置的场景。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for ShowOpsEvaluatorTemplate
        :type request: :class:`huaweicloudsdkagentarts.v1.ShowOpsEvaluatorTemplateRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.ShowOpsEvaluatorTemplateResponse`
        """
        http_info = self._show_ops_evaluator_template_http_info(request)
        return self._call_api(**http_info)

    def show_ops_evaluator_template_invoker(self, request):
        http_info = self._show_ops_evaluator_template_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _show_ops_evaluator_template_http_info(cls, request):
        http_info = {
            "method": "GET",
            "resource_path": "/v1/ops/evaluator-templates/{template_id}",
            "request_type": request.__class__.__name__,
            "response_type": "ShowOpsEvaluatorTemplateResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'template_id' in local_var_params:
            path_params['template_id'] = local_var_params['template_id']

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def list_ops_evolution_quotas(self, request):
        r"""查询账号配额

        获取当前认证账号的有效配额信息，包括配额类型、配额值和已使用数量。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for ListOpsEvolutionQuotas
        :type request: :class:`huaweicloudsdkagentarts.v1.ListOpsEvolutionQuotasRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.ListOpsEvolutionQuotasResponse`
        """
        http_info = self._list_ops_evolution_quotas_http_info(request)
        return self._call_api(**http_info)

    def list_ops_evolution_quotas_invoker(self, request):
        http_info = self._list_ops_evolution_quotas_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _list_ops_evolution_quotas_http_info(cls, request):
        http_info = {
            "method": "GET",
            "resource_path": "/v1/ops/evolution-quotas",
            "request_type": request.__class__.__name__,
            "response_type": "ListOpsEvolutionQuotasResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def batch_create_ops_agent_tuning_task_tags(self, request):
        r"""批量添加智能体优化任务标签

        批量添加智能体优化任务标签。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for BatchCreateOpsAgentTuningTaskTags
        :type request: :class:`huaweicloudsdkagentarts.v1.BatchCreateOpsAgentTuningTaskTagsRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.BatchCreateOpsAgentTuningTaskTagsResponse`
        """
        http_info = self._batch_create_ops_agent_tuning_task_tags_http_info(request)
        return self._call_api(**http_info)

    def batch_create_ops_agent_tuning_task_tags_invoker(self, request):
        http_info = self._batch_create_ops_agent_tuning_task_tags_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _batch_create_ops_agent_tuning_task_tags_http_info(cls, request):
        http_info = {
            "method": "POST",
            "resource_path": "/v1/agent-tuning-tasks/{agent_tuning_task_id}/tags/create",
            "request_type": request.__class__.__name__,
            "response_type": "BatchCreateOpsAgentTuningTaskTagsResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'agent_tuning_task_id' in local_var_params:
            path_params['agent_tuning_task_id'] = local_var_params['agent_tuning_task_id']

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if 'body' in local_var_params:
            body = local_var_params['body']
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def batch_create_ops_analysis_task_tags(self, request):
        r"""批量添加分析任务标签

        批量添加分析任务标签。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for BatchCreateOpsAnalysisTaskTags
        :type request: :class:`huaweicloudsdkagentarts.v1.BatchCreateOpsAnalysisTaskTagsRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.BatchCreateOpsAnalysisTaskTagsResponse`
        """
        http_info = self._batch_create_ops_analysis_task_tags_http_info(request)
        return self._call_api(**http_info)

    def batch_create_ops_analysis_task_tags_invoker(self, request):
        http_info = self._batch_create_ops_analysis_task_tags_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _batch_create_ops_analysis_task_tags_http_info(cls, request):
        http_info = {
            "method": "POST",
            "resource_path": "/v1/analysis-tasks/{analysis_task_id}/tags/create",
            "request_type": request.__class__.__name__,
            "response_type": "BatchCreateOpsAnalysisTaskTagsResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'analysis_task_id' in local_var_params:
            path_params['analysis_task_id'] = local_var_params['analysis_task_id']

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if 'body' in local_var_params:
            body = local_var_params['body']
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def batch_create_ops_model_tuning_task_tags(self, request):
        r"""批量添加模型优化任务标签

        批量添加模型优化任务标签。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for BatchCreateOpsModelTuningTaskTags
        :type request: :class:`huaweicloudsdkagentarts.v1.BatchCreateOpsModelTuningTaskTagsRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.BatchCreateOpsModelTuningTaskTagsResponse`
        """
        http_info = self._batch_create_ops_model_tuning_task_tags_http_info(request)
        return self._call_api(**http_info)

    def batch_create_ops_model_tuning_task_tags_invoker(self, request):
        http_info = self._batch_create_ops_model_tuning_task_tags_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _batch_create_ops_model_tuning_task_tags_http_info(cls, request):
        http_info = {
            "method": "POST",
            "resource_path": "/v1/model-tuning-tasks/{task_id}/tags/create",
            "request_type": request.__class__.__name__,
            "response_type": "BatchCreateOpsModelTuningTaskTagsResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'task_id' in local_var_params:
            path_params['task_id'] = local_var_params['task_id']

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if 'body' in local_var_params:
            body = local_var_params['body']
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def batch_delete_ops_agent_tuning_task_tags(self, request):
        r"""批量删除智能体优化任务标签

        批量删除智能体优化任务标签。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for BatchDeleteOpsAgentTuningTaskTags
        :type request: :class:`huaweicloudsdkagentarts.v1.BatchDeleteOpsAgentTuningTaskTagsRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.BatchDeleteOpsAgentTuningTaskTagsResponse`
        """
        http_info = self._batch_delete_ops_agent_tuning_task_tags_http_info(request)
        return self._call_api(**http_info)

    def batch_delete_ops_agent_tuning_task_tags_invoker(self, request):
        http_info = self._batch_delete_ops_agent_tuning_task_tags_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _batch_delete_ops_agent_tuning_task_tags_http_info(cls, request):
        http_info = {
            "method": "POST",
            "resource_path": "/v1/agent-tuning-tasks/{agent_tuning_task_id}/tags/delete",
            "request_type": request.__class__.__name__,
            "response_type": "BatchDeleteOpsAgentTuningTaskTagsResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'agent_tuning_task_id' in local_var_params:
            path_params['agent_tuning_task_id'] = local_var_params['agent_tuning_task_id']

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if 'body' in local_var_params:
            body = local_var_params['body']
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def batch_delete_ops_analysis_task_tags(self, request):
        r"""批量删除分析任务标签

        批量删除分析任务标签。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for BatchDeleteOpsAnalysisTaskTags
        :type request: :class:`huaweicloudsdkagentarts.v1.BatchDeleteOpsAnalysisTaskTagsRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.BatchDeleteOpsAnalysisTaskTagsResponse`
        """
        http_info = self._batch_delete_ops_analysis_task_tags_http_info(request)
        return self._call_api(**http_info)

    def batch_delete_ops_analysis_task_tags_invoker(self, request):
        http_info = self._batch_delete_ops_analysis_task_tags_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _batch_delete_ops_analysis_task_tags_http_info(cls, request):
        http_info = {
            "method": "POST",
            "resource_path": "/v1/analysis-tasks/{analysis_task_id}/tags/delete",
            "request_type": request.__class__.__name__,
            "response_type": "BatchDeleteOpsAnalysisTaskTagsResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'analysis_task_id' in local_var_params:
            path_params['analysis_task_id'] = local_var_params['analysis_task_id']

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if 'body' in local_var_params:
            body = local_var_params['body']
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def batch_delete_ops_model_tuning_task_tags(self, request):
        r"""批量删除模型优化任务标签

        批量删除模型优化任务标签。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for BatchDeleteOpsModelTuningTaskTags
        :type request: :class:`huaweicloudsdkagentarts.v1.BatchDeleteOpsModelTuningTaskTagsRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.BatchDeleteOpsModelTuningTaskTagsResponse`
        """
        http_info = self._batch_delete_ops_model_tuning_task_tags_http_info(request)
        return self._call_api(**http_info)

    def batch_delete_ops_model_tuning_task_tags_invoker(self, request):
        http_info = self._batch_delete_ops_model_tuning_task_tags_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _batch_delete_ops_model_tuning_task_tags_http_info(cls, request):
        http_info = {
            "method": "POST",
            "resource_path": "/v1/model-tuning-tasks/{task_id}/tags/delete",
            "request_type": request.__class__.__name__,
            "response_type": "BatchDeleteOpsModelTuningTaskTagsResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'task_id' in local_var_params:
            path_params['task_id'] = local_var_params['task_id']

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if 'body' in local_var_params:
            body = local_var_params['body']
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def list_all_ops_agent_tuning_task_tags(self, request):
        r"""查询账号下所有智能体优化任务标签列表

        查询账号下所有智能体优化任务标签列表。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for ListAllOpsAgentTuningTaskTags
        :type request: :class:`huaweicloudsdkagentarts.v1.ListAllOpsAgentTuningTaskTagsRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.ListAllOpsAgentTuningTaskTagsResponse`
        """
        http_info = self._list_all_ops_agent_tuning_task_tags_http_info(request)
        return self._call_api(**http_info)

    def list_all_ops_agent_tuning_task_tags_invoker(self, request):
        http_info = self._list_all_ops_agent_tuning_task_tags_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _list_all_ops_agent_tuning_task_tags_http_info(cls, request):
        http_info = {
            "method": "GET",
            "resource_path": "/v1/agent-tuning-tasks/tags",
            "request_type": request.__class__.__name__,
            "response_type": "ListAllOpsAgentTuningTaskTagsResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}

        query_params = []
        if 'offset' in local_var_params:
            query_params.append(('offset', local_var_params['offset']))
        if 'limit' in local_var_params:
            query_params.append(('limit', local_var_params['limit']))

        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def list_all_ops_analysis_task_tags(self, request):
        r"""查询账号下所有分析任务标签列表

        查询账号下所有分析任务标签列表。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for ListAllOpsAnalysisTaskTags
        :type request: :class:`huaweicloudsdkagentarts.v1.ListAllOpsAnalysisTaskTagsRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.ListAllOpsAnalysisTaskTagsResponse`
        """
        http_info = self._list_all_ops_analysis_task_tags_http_info(request)
        return self._call_api(**http_info)

    def list_all_ops_analysis_task_tags_invoker(self, request):
        http_info = self._list_all_ops_analysis_task_tags_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _list_all_ops_analysis_task_tags_http_info(cls, request):
        http_info = {
            "method": "GET",
            "resource_path": "/v1/analysis-tasks/tags",
            "request_type": request.__class__.__name__,
            "response_type": "ListAllOpsAnalysisTaskTagsResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}

        query_params = []
        if 'offset' in local_var_params:
            query_params.append(('offset', local_var_params['offset']))
        if 'limit' in local_var_params:
            query_params.append(('limit', local_var_params['limit']))

        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def list_all_ops_model_tuning_task_tags(self, request):
        r"""查询账号下所有模型优化任务标签列表

        查询账号下所有模型优化任务标签列表。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for ListAllOpsModelTuningTaskTags
        :type request: :class:`huaweicloudsdkagentarts.v1.ListAllOpsModelTuningTaskTagsRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.ListAllOpsModelTuningTaskTagsResponse`
        """
        http_info = self._list_all_ops_model_tuning_task_tags_http_info(request)
        return self._call_api(**http_info)

    def list_all_ops_model_tuning_task_tags_invoker(self, request):
        http_info = self._list_all_ops_model_tuning_task_tags_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _list_all_ops_model_tuning_task_tags_http_info(cls, request):
        http_info = {
            "method": "GET",
            "resource_path": "/v1/model-tuning-tasks/tags",
            "request_type": request.__class__.__name__,
            "response_type": "ListAllOpsModelTuningTaskTagsResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}

        query_params = []
        if 'offset' in local_var_params:
            query_params.append(('offset', local_var_params['offset']))
        if 'limit' in local_var_params:
            query_params.append(('limit', local_var_params['limit']))

        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def list_ops_agent_tuning_task_tags(self, request):
        r"""查询智能体优化任务标签列表

        查询智能体优化任务标签列表。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for ListOpsAgentTuningTaskTags
        :type request: :class:`huaweicloudsdkagentarts.v1.ListOpsAgentTuningTaskTagsRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.ListOpsAgentTuningTaskTagsResponse`
        """
        http_info = self._list_ops_agent_tuning_task_tags_http_info(request)
        return self._call_api(**http_info)

    def list_ops_agent_tuning_task_tags_invoker(self, request):
        http_info = self._list_ops_agent_tuning_task_tags_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _list_ops_agent_tuning_task_tags_http_info(cls, request):
        http_info = {
            "method": "GET",
            "resource_path": "/v1/agent-tuning-tasks/{agent_tuning_task_id}/tags",
            "request_type": request.__class__.__name__,
            "response_type": "ListOpsAgentTuningTaskTagsResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'agent_tuning_task_id' in local_var_params:
            path_params['agent_tuning_task_id'] = local_var_params['agent_tuning_task_id']

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def list_ops_agent_tuning_tasks_by_tags(self, request):
        r"""根据标签查询智能体优化任务列表

        根据标签查询智能体优化任务列表。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for ListOpsAgentTuningTasksByTags
        :type request: :class:`huaweicloudsdkagentarts.v1.ListOpsAgentTuningTasksByTagsRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.ListOpsAgentTuningTasksByTagsResponse`
        """
        http_info = self._list_ops_agent_tuning_tasks_by_tags_http_info(request)
        return self._call_api(**http_info)

    def list_ops_agent_tuning_tasks_by_tags_invoker(self, request):
        http_info = self._list_ops_agent_tuning_tasks_by_tags_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _list_ops_agent_tuning_tasks_by_tags_http_info(cls, request):
        http_info = {
            "method": "POST",
            "resource_path": "/v1/agent-tuning-tasks/resource-instances/filter",
            "request_type": request.__class__.__name__,
            "response_type": "ListOpsAgentTuningTasksByTagsResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}

        query_params = []
        if 'offset' in local_var_params:
            query_params.append(('offset', local_var_params['offset']))
        if 'limit' in local_var_params:
            query_params.append(('limit', local_var_params['limit']))

        header_params = {}

        form_params = {}

        body = None
        if 'body' in local_var_params:
            body = local_var_params['body']
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def list_ops_analysis_task_tags(self, request):
        r"""查询分析任务标签列表

        查询分析任务标签列表。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for ListOpsAnalysisTaskTags
        :type request: :class:`huaweicloudsdkagentarts.v1.ListOpsAnalysisTaskTagsRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.ListOpsAnalysisTaskTagsResponse`
        """
        http_info = self._list_ops_analysis_task_tags_http_info(request)
        return self._call_api(**http_info)

    def list_ops_analysis_task_tags_invoker(self, request):
        http_info = self._list_ops_analysis_task_tags_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _list_ops_analysis_task_tags_http_info(cls, request):
        http_info = {
            "method": "GET",
            "resource_path": "/v1/analysis-tasks/{analysis_task_id}/tags",
            "request_type": request.__class__.__name__,
            "response_type": "ListOpsAnalysisTaskTagsResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'analysis_task_id' in local_var_params:
            path_params['analysis_task_id'] = local_var_params['analysis_task_id']

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def list_ops_analysis_tasks_by_tags(self, request):
        r"""根据标签查询分析任务列表

        根据标签查询分析任务列表。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for ListOpsAnalysisTasksByTags
        :type request: :class:`huaweicloudsdkagentarts.v1.ListOpsAnalysisTasksByTagsRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.ListOpsAnalysisTasksByTagsResponse`
        """
        http_info = self._list_ops_analysis_tasks_by_tags_http_info(request)
        return self._call_api(**http_info)

    def list_ops_analysis_tasks_by_tags_invoker(self, request):
        http_info = self._list_ops_analysis_tasks_by_tags_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _list_ops_analysis_tasks_by_tags_http_info(cls, request):
        http_info = {
            "method": "POST",
            "resource_path": "/v1/analysis-tasks/resource-instances/filter",
            "request_type": request.__class__.__name__,
            "response_type": "ListOpsAnalysisTasksByTagsResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}

        query_params = []
        if 'offset' in local_var_params:
            query_params.append(('offset', local_var_params['offset']))
        if 'limit' in local_var_params:
            query_params.append(('limit', local_var_params['limit']))

        header_params = {}

        form_params = {}

        body = None
        if 'body' in local_var_params:
            body = local_var_params['body']
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def list_ops_model_tuning_task_tags(self, request):
        r"""查询模型优化任务标签列表

        查询模型优化任务标签列表。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for ListOpsModelTuningTaskTags
        :type request: :class:`huaweicloudsdkagentarts.v1.ListOpsModelTuningTaskTagsRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.ListOpsModelTuningTaskTagsResponse`
        """
        http_info = self._list_ops_model_tuning_task_tags_http_info(request)
        return self._call_api(**http_info)

    def list_ops_model_tuning_task_tags_invoker(self, request):
        http_info = self._list_ops_model_tuning_task_tags_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _list_ops_model_tuning_task_tags_http_info(cls, request):
        http_info = {
            "method": "GET",
            "resource_path": "/v1/model-tuning-tasks/{task_id}/tags",
            "request_type": request.__class__.__name__,
            "response_type": "ListOpsModelTuningTaskTagsResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'task_id' in local_var_params:
            path_params['task_id'] = local_var_params['task_id']

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def list_ops_model_tuning_tasks_by_tags(self, request):
        r"""根据标签查询模型优化任务列表

        根据标签查询模型优化任务列表。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for ListOpsModelTuningTasksByTags
        :type request: :class:`huaweicloudsdkagentarts.v1.ListOpsModelTuningTasksByTagsRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.ListOpsModelTuningTasksByTagsResponse`
        """
        http_info = self._list_ops_model_tuning_tasks_by_tags_http_info(request)
        return self._call_api(**http_info)

    def list_ops_model_tuning_tasks_by_tags_invoker(self, request):
        http_info = self._list_ops_model_tuning_tasks_by_tags_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _list_ops_model_tuning_tasks_by_tags_http_info(cls, request):
        http_info = {
            "method": "POST",
            "resource_path": "/v1/model-tuning-tasks/resource-instances/filter",
            "request_type": request.__class__.__name__,
            "response_type": "ListOpsModelTuningTasksByTagsResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}

        query_params = []
        if 'offset' in local_var_params:
            query_params.append(('offset', local_var_params['offset']))
        if 'limit' in local_var_params:
            query_params.append(('limit', local_var_params['limit']))

        header_params = {}

        form_params = {}

        body = None
        if 'body' in local_var_params:
            body = local_var_params['body']
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def show_ops_agent_tuning_task_nums_by_tags(self, request):
        r"""根据标签查询智能体优化任务数量

        根据标签查询智能体优化任务数量。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for ShowOpsAgentTuningTaskNumsByTags
        :type request: :class:`huaweicloudsdkagentarts.v1.ShowOpsAgentTuningTaskNumsByTagsRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.ShowOpsAgentTuningTaskNumsByTagsResponse`
        """
        http_info = self._show_ops_agent_tuning_task_nums_by_tags_http_info(request)
        return self._call_api(**http_info)

    def show_ops_agent_tuning_task_nums_by_tags_invoker(self, request):
        http_info = self._show_ops_agent_tuning_task_nums_by_tags_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _show_ops_agent_tuning_task_nums_by_tags_http_info(cls, request):
        http_info = {
            "method": "POST",
            "resource_path": "/v1/agent-tuning-tasks/resource-instances/count",
            "request_type": request.__class__.__name__,
            "response_type": "ShowOpsAgentTuningTaskNumsByTagsResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if 'body' in local_var_params:
            body = local_var_params['body']
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def show_ops_analysis_task_nums_by_tags(self, request):
        r"""根据标签查询分析任务数量

        根据标签查询分析任务数量。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for ShowOpsAnalysisTaskNumsByTags
        :type request: :class:`huaweicloudsdkagentarts.v1.ShowOpsAnalysisTaskNumsByTagsRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.ShowOpsAnalysisTaskNumsByTagsResponse`
        """
        http_info = self._show_ops_analysis_task_nums_by_tags_http_info(request)
        return self._call_api(**http_info)

    def show_ops_analysis_task_nums_by_tags_invoker(self, request):
        http_info = self._show_ops_analysis_task_nums_by_tags_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _show_ops_analysis_task_nums_by_tags_http_info(cls, request):
        http_info = {
            "method": "POST",
            "resource_path": "/v1/analysis-tasks/resource-instances/count",
            "request_type": request.__class__.__name__,
            "response_type": "ShowOpsAnalysisTaskNumsByTagsResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if 'body' in local_var_params:
            body = local_var_params['body']
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def show_ops_model_tuning_task_nums_by_tags(self, request):
        r"""根据标签查询模型优化任务数量

        根据标签查询模型优化任务数量。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for ShowOpsModelTuningTaskNumsByTags
        :type request: :class:`huaweicloudsdkagentarts.v1.ShowOpsModelTuningTaskNumsByTagsRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.ShowOpsModelTuningTaskNumsByTagsResponse`
        """
        http_info = self._show_ops_model_tuning_task_nums_by_tags_http_info(request)
        return self._call_api(**http_info)

    def show_ops_model_tuning_task_nums_by_tags_invoker(self, request):
        http_info = self._show_ops_model_tuning_task_nums_by_tags_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _show_ops_model_tuning_task_nums_by_tags_http_info(cls, request):
        http_info = {
            "method": "POST",
            "resource_path": "/v1/model-tuning-tasks/resource-instances/count",
            "request_type": request.__class__.__name__,
            "response_type": "ShowOpsModelTuningTaskNumsByTagsResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if 'body' in local_var_params:
            body = local_var_params['body']
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def create_ops_label(self, request):
        r"""创建标签

        该接口用于创建新标签，支持文本标签和布尔类型的自定义标签，适用于资源分类、数据标注和标签管理的场景。
        适用场景：
        - 在评估任务管理中，创建新的标签以便对任务进行分类标记（如按业务线、优先级分类）。
        - 根据业务发展需要，扩展现有的标签系统，增加新的数据分类维度，支持更细粒度的数据管理。
        - 建立标准化的标签体系，将分散的资源通过标签进行关联和统一管理，提升使用效率。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for CreateOpsLabel
        :type request: :class:`huaweicloudsdkagentarts.v1.CreateOpsLabelRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.CreateOpsLabelResponse`
        """
        http_info = self._create_ops_label_http_info(request)
        return self._call_api(**http_info)

    def create_ops_label_invoker(self, request):
        http_info = self._create_ops_label_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _create_ops_label_http_info(cls, request):
        http_info = {
            "method": "POST",
            "resource_path": "/v1/ops/labels",
            "request_type": request.__class__.__name__,
            "response_type": "CreateOpsLabelResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if 'body' in local_var_params:
            body = local_var_params['body']
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def list_ops_labels(self, request):
        r"""获取标签列表

        该接口用于获取系统中所有标签的信息列表，支持分页查询和类型筛选，适用于标签管理和选择查询的场景。
        适用场景：
        - 查看系统中可用的所有标签资源。
        - 在评估任务中选择合适的标签进行分类。
        - 看标签的详细信息，维护标签体系的完整性。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for ListOpsLabels
        :type request: :class:`huaweicloudsdkagentarts.v1.ListOpsLabelsRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.ListOpsLabelsResponse`
        """
        http_info = self._list_ops_labels_http_info(request)
        return self._call_api(**http_info)

    def list_ops_labels_invoker(self, request):
        http_info = self._list_ops_labels_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _list_ops_labels_http_info(cls, request):
        http_info = {
            "method": "GET",
            "resource_path": "/v1/ops/labels",
            "request_type": request.__class__.__name__,
            "response_type": "ListOpsLabelsResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}

        query_params = []
        if 'offset' in local_var_params:
            query_params.append(('offset', local_var_params['offset']))
        if 'limit' in local_var_params:
            query_params.append(('limit', local_var_params['limit']))

        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def show_ops_label(self, request):
        r"""获取标签详情

        该接口用于获取标签的详细信息，包括标签名称、类型、描述和关联的标注项，适用于标签详情查看和标签管理的场景。
        适用场景：
        - 查看标签的完整配置信息和关联内容。
        - 审核和验证标签的使用范围和限制。
        - 标签系统维护和数据质量检查。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for ShowOpsLabel
        :type request: :class:`huaweicloudsdkagentarts.v1.ShowOpsLabelRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.ShowOpsLabelResponse`
        """
        http_info = self._show_ops_label_http_info(request)
        return self._call_api(**http_info)

    def show_ops_label_invoker(self, request):
        http_info = self._show_ops_label_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _show_ops_label_http_info(cls, request):
        http_info = {
            "method": "GET",
            "resource_path": "/v1/ops/labels/{label_id}",
            "request_type": request.__class__.__name__,
            "response_type": "ShowOpsLabelResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'label_id' in local_var_params:
            path_params['label_id'] = local_var_params['label_id']

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def update_ops_label(self, request):
        r"""更新标签

        该接口用于更新标签信息，支持修改标签名称、描述和标注项，适用于标签内容维护和完善的场景。
        适用场景：
        - 更新标签的描述信息以反映最新使用场景。
        - 添加或修改标签的支持选项和枚举值。
        - 修正标签配置以适应业务需求变化。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for UpdateOpsLabel
        :type request: :class:`huaweicloudsdkagentarts.v1.UpdateOpsLabelRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.UpdateOpsLabelResponse`
        """
        http_info = self._update_ops_label_http_info(request)
        return self._call_api(**http_info)

    def update_ops_label_invoker(self, request):
        http_info = self._update_ops_label_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _update_ops_label_http_info(cls, request):
        http_info = {
            "method": "PUT",
            "resource_path": "/v1/ops/labels/{label_id}",
            "request_type": request.__class__.__name__,
            "response_type": "UpdateOpsLabelResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'label_id' in local_var_params:
            path_params['label_id'] = local_var_params['label_id']

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if 'body' in local_var_params:
            body = local_var_params['body']
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def create_ops_model_deployment(self, request):
        r"""创建模型部署

        本接口用于将模型产物发布为在线推理服务，需指定底层ModelArts资源（资源池、规格、实例数）与鉴权配置。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for CreateOpsModelDeployment
        :type request: :class:`huaweicloudsdkagentarts.v1.CreateOpsModelDeploymentRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.CreateOpsModelDeploymentResponse`
        """
        http_info = self._create_ops_model_deployment_http_info(request)
        return self._call_api(**http_info)

    def create_ops_model_deployment_invoker(self, request):
        http_info = self._create_ops_model_deployment_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _create_ops_model_deployment_http_info(cls, request):
        http_info = {
            "method": "POST",
            "resource_path": "/v1/ops/model-deployments",
            "request_type": request.__class__.__name__,
            "response_type": "CreateOpsModelDeploymentResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if 'body' in local_var_params:
            body = local_var_params['body']
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def delete_ops_model_deployment(self, request):
        r"""删除模型部署

        本接口用于彻底销毁指定的模型优化任务模型部署实例。除了清除数据库记录，还会联动底层平台彻底释放挂载的算力空间，操作不可逆。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for DeleteOpsModelDeployment
        :type request: :class:`huaweicloudsdkagentarts.v1.DeleteOpsModelDeploymentRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.DeleteOpsModelDeploymentResponse`
        """
        http_info = self._delete_ops_model_deployment_http_info(request)
        return self._call_api(**http_info)

    def delete_ops_model_deployment_invoker(self, request):
        http_info = self._delete_ops_model_deployment_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _delete_ops_model_deployment_http_info(cls, request):
        http_info = {
            "method": "DELETE",
            "resource_path": "/v1/ops/model-deployments/{deployment_id}",
            "request_type": request.__class__.__name__,
            "response_type": "DeleteOpsModelDeploymentResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'deployment_id' in local_var_params:
            path_params['deployment_id'] = local_var_params['deployment_id']

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def list_ops_model_deployments(self, request):
        r"""查询模型部署列表

        本接口用于分页查询当前租户下的模型部署任务列表，支持按任务ID、状态、名称等多维度过滤，并返回全局状态统计。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for ListOpsModelDeployments
        :type request: :class:`huaweicloudsdkagentarts.v1.ListOpsModelDeploymentsRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.ListOpsModelDeploymentsResponse`
        """
        http_info = self._list_ops_model_deployments_http_info(request)
        return self._call_api(**http_info)

    def list_ops_model_deployments_invoker(self, request):
        http_info = self._list_ops_model_deployments_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _list_ops_model_deployments_http_info(cls, request):
        http_info = {
            "method": "GET",
            "resource_path": "/v1/ops/model-deployments",
            "request_type": request.__class__.__name__,
            "response_type": "ListOpsModelDeploymentsResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}

        query_params = []
        if 'offset' in local_var_params:
            query_params.append(('offset', local_var_params['offset']))
        if 'limit' in local_var_params:
            query_params.append(('limit', local_var_params['limit']))
        if 'task_id' in local_var_params:
            query_params.append(('task_id', local_var_params['task_id']))
        if 'status' in local_var_params:
            query_params.append(('status', local_var_params['status']))
        if 'model_service_name' in local_var_params:
            query_params.append(('model_service_name', local_var_params['model_service_name']))
        if 'model_name' in local_var_params:
            query_params.append(('model_name', local_var_params['model_name']))

        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def show_ops_model_deployment(self, request):
        r"""查询模型部署详情

        本接口用于精确获取某个指定部署任务的全景元数据。与列表查询相比，它无需复杂过滤，直接通过唯一的 deployment_id 命中目标，返回包括绑定的智能体信息、上下游服务ID、最新运行状态以及最终生成的推理API调用地址等核心字段。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for ShowOpsModelDeployment
        :type request: :class:`huaweicloudsdkagentarts.v1.ShowOpsModelDeploymentRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.ShowOpsModelDeploymentResponse`
        """
        http_info = self._show_ops_model_deployment_http_info(request)
        return self._call_api(**http_info)

    def show_ops_model_deployment_invoker(self, request):
        http_info = self._show_ops_model_deployment_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _show_ops_model_deployment_http_info(cls, request):
        http_info = {
            "method": "GET",
            "resource_path": "/v1/ops/model-deployments/{deployment_id}",
            "request_type": request.__class__.__name__,
            "response_type": "ShowOpsModelDeploymentResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'deployment_id' in local_var_params:
            path_params['deployment_id'] = local_var_params['deployment_id']

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def start_ops_model_deployment(self, request):
        r"""启动模型部署

        本接口用于启动已停止（stopped）的部署任务。系统会直接读取历史保留的资源与规格配置，重新向底层申请算力拉起服务。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for StartOpsModelDeployment
        :type request: :class:`huaweicloudsdkagentarts.v1.StartOpsModelDeploymentRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.StartOpsModelDeploymentResponse`
        """
        http_info = self._start_ops_model_deployment_http_info(request)
        return self._call_api(**http_info)

    def start_ops_model_deployment_invoker(self, request):
        http_info = self._start_ops_model_deployment_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _start_ops_model_deployment_http_info(cls, request):
        http_info = {
            "method": "POST",
            "resource_path": "/v1/ops/model-deployments/{deployment_id}/start",
            "request_type": request.__class__.__name__,
            "response_type": "StartOpsModelDeploymentResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'deployment_id' in local_var_params:
            path_params['deployment_id'] = local_var_params['deployment_id']

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def stop_ops_model_deployment(self, request):
        r"""停止模型部署

        本接口用于对运行中的服务执行“软下线”。任务停止后将释放计算实例以停止计费，但会保留部署配置与服务端点记录。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for StopOpsModelDeployment
        :type request: :class:`huaweicloudsdkagentarts.v1.StopOpsModelDeploymentRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.StopOpsModelDeploymentResponse`
        """
        http_info = self._stop_ops_model_deployment_http_info(request)
        return self._call_api(**http_info)

    def stop_ops_model_deployment_invoker(self, request):
        http_info = self._stop_ops_model_deployment_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _stop_ops_model_deployment_http_info(cls, request):
        http_info = {
            "method": "POST",
            "resource_path": "/v1/ops/model-deployments/{deployment_id}/stop",
            "request_type": request.__class__.__name__,
            "response_type": "StopOpsModelDeploymentResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'deployment_id' in local_var_params:
            path_params['deployment_id'] = local_var_params['deployment_id']

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def create_ops_model_tuning_task(self, request):
        r"""创建模型优化任务

        本接口用于创建一个全新的模型优化任务。并配置训练任务中所使用的大模型、数据集与超参配置。
        智能体优化的目的是对智能体或工作流中的大模型进行端到端的定向调优，通过强化学习算法提升模型在特定业务场景下的推理与表达能力。任务创建后默认进入“草稿”状态。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for CreateOpsModelTuningTask
        :type request: :class:`huaweicloudsdkagentarts.v1.CreateOpsModelTuningTaskRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.CreateOpsModelTuningTaskResponse`
        """
        http_info = self._create_ops_model_tuning_task_http_info(request)
        return self._call_api(**http_info)

    def create_ops_model_tuning_task_invoker(self, request):
        http_info = self._create_ops_model_tuning_task_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _create_ops_model_tuning_task_http_info(cls, request):
        http_info = {
            "method": "POST",
            "resource_path": "/v1/ops/model-tuning-tasks",
            "request_type": request.__class__.__name__,
            "response_type": "CreateOpsModelTuningTaskResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if 'body' in local_var_params:
            body = local_var_params['body']
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def delete_ops_model_tuning_task(self, request):
        r"""删除模型优化任务

        本接口用于彻底删除指定的模型优化任务记录，系统会同步清除数据库元数据并通知底层平台清理相关临时空间。删除操作不可恢复，请谨慎操作。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for DeleteOpsModelTuningTask
        :type request: :class:`huaweicloudsdkagentarts.v1.DeleteOpsModelTuningTaskRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.DeleteOpsModelTuningTaskResponse`
        """
        http_info = self._delete_ops_model_tuning_task_http_info(request)
        return self._call_api(**http_info)

    def delete_ops_model_tuning_task_invoker(self, request):
        http_info = self._delete_ops_model_tuning_task_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _delete_ops_model_tuning_task_http_info(cls, request):
        http_info = {
            "method": "DELETE",
            "resource_path": "/v1/ops/model-tuning-tasks/{task_id}",
            "request_type": request.__class__.__name__,
            "response_type": "DeleteOpsModelTuningTaskResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'task_id' in local_var_params:
            path_params['task_id'] = local_var_params['task_id']

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def execute_ops_model_tuning_task(self, request):
        r"""执行模型优化任务

        本接口用于正式触发处于草稿状态的任务，系统接单后将向底层计算平台正式提交训练作业，进入实际的算力调度与模型迭代阶段。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for ExecuteOpsModelTuningTask
        :type request: :class:`huaweicloudsdkagentarts.v1.ExecuteOpsModelTuningTaskRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.ExecuteOpsModelTuningTaskResponse`
        """
        http_info = self._execute_ops_model_tuning_task_http_info(request)
        return self._call_api(**http_info)

    def execute_ops_model_tuning_task_invoker(self, request):
        http_info = self._execute_ops_model_tuning_task_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _execute_ops_model_tuning_task_http_info(cls, request):
        http_info = {
            "method": "POST",
            "resource_path": "/v1/ops/model-tuning-tasks/{task_id}/execute",
            "request_type": request.__class__.__name__,
            "response_type": "ExecuteOpsModelTuningTaskResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'task_id' in local_var_params:
            path_params['task_id'] = local_var_params['task_id']

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def list_ops_model_tuning_task_metrics(self, request):
        r"""查询模型优化任务指标列表

        本接口用于拉取训练过程中产生的核心评估指标数据，通常按迭代步数（Step/Epoch）时序返回。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for ListOpsModelTuningTaskMetrics
        :type request: :class:`huaweicloudsdkagentarts.v1.ListOpsModelTuningTaskMetricsRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.ListOpsModelTuningTaskMetricsResponse`
        """
        http_info = self._list_ops_model_tuning_task_metrics_http_info(request)
        return self._call_api(**http_info)

    def list_ops_model_tuning_task_metrics_invoker(self, request):
        http_info = self._list_ops_model_tuning_task_metrics_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _list_ops_model_tuning_task_metrics_http_info(cls, request):
        http_info = {
            "method": "GET",
            "resource_path": "/v1/ops/model-tuning-tasks/{task_id}/metrics",
            "request_type": request.__class__.__name__,
            "response_type": "ListOpsModelTuningTaskMetricsResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'task_id' in local_var_params:
            path_params['task_id'] = local_var_params['task_id']

        query_params = []
        if 'offset' in local_var_params:
            query_params.append(('offset', local_var_params['offset']))
        if 'limit' in local_var_params:
            query_params.append(('limit', local_var_params['limit']))

        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def list_ops_model_tuning_task_products(self, request):
        r"""查询模型优化任务产物列表

        本接口用于检索任务成功结束后生成的全部模型产物（Checkpoints/最终模型文件），包含产物的唯一标识、版本号及存储位置。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for ListOpsModelTuningTaskProducts
        :type request: :class:`huaweicloudsdkagentarts.v1.ListOpsModelTuningTaskProductsRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.ListOpsModelTuningTaskProductsResponse`
        """
        http_info = self._list_ops_model_tuning_task_products_http_info(request)
        return self._call_api(**http_info)

    def list_ops_model_tuning_task_products_invoker(self, request):
        http_info = self._list_ops_model_tuning_task_products_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _list_ops_model_tuning_task_products_http_info(cls, request):
        http_info = {
            "method": "GET",
            "resource_path": "/v1/ops/model-tuning-tasks/{task_id}/products",
            "request_type": request.__class__.__name__,
            "response_type": "ListOpsModelTuningTaskProductsResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'task_id' in local_var_params:
            path_params['task_id'] = local_var_params['task_id']

        query_params = []
        if 'offset' in local_var_params:
            query_params.append(('offset', local_var_params['offset']))
        if 'limit' in local_var_params:
            query_params.append(('limit', local_var_params['limit']))
        if 'name' in local_var_params:
            query_params.append(('name', local_var_params['name']))

        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def list_ops_model_tuning_tasks(self, request):
        r"""查询模型优化任务列表

        本接口用于查询当前租户下的模型优化任务列表，支持通过任务名称和任务状态进行过滤，并支持分页功能。同时，响应中会返回全局状态的分组统计信息。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for ListOpsModelTuningTasks
        :type request: :class:`huaweicloudsdkagentarts.v1.ListOpsModelTuningTasksRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.ListOpsModelTuningTasksResponse`
        """
        http_info = self._list_ops_model_tuning_tasks_http_info(request)
        return self._call_api(**http_info)

    def list_ops_model_tuning_tasks_invoker(self, request):
        http_info = self._list_ops_model_tuning_tasks_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _list_ops_model_tuning_tasks_http_info(cls, request):
        http_info = {
            "method": "GET",
            "resource_path": "/v1/ops/model-tuning-tasks",
            "request_type": request.__class__.__name__,
            "response_type": "ListOpsModelTuningTasksResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}

        query_params = []
        if 'offset' in local_var_params:
            query_params.append(('offset', local_var_params['offset']))
        if 'limit' in local_var_params:
            query_params.append(('limit', local_var_params['limit']))
        if 'name' in local_var_params:
            query_params.append(('name', local_var_params['name']))
        if 'status' in local_var_params:
            query_params.append(('status', local_var_params['status']))
        if 'tag_key_exists' in local_var_params:
            query_params.append(('tag_key_exists', local_var_params['tag_key_exists']))
            collection_formats['tag_key_exists'] = 'multi'
        if 'tag_key_matches' in local_var_params:
            query_params.append(('tag_key_matches', local_var_params['tag_key_matches']))
            collection_formats['tag_key_matches'] = 'multi'
        if 'tag_value_matches' in local_var_params:
            query_params.append(('tag_value_matches', local_var_params['tag_value_matches']))
            collection_formats['tag_value_matches'] = 'multi'
        if 'tag_match_policy' in local_var_params:
            query_params.append(('tag_match_policy', local_var_params['tag_match_policy']))

        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def show_ops_model_tuning_task(self, request):
        r"""查询模型优化任务详情

        本接口根据唯一ID获取单个模型优化任务的全量元数据，涵盖底层算力配置、详尽的超参数设定、数据集绑定及实时运行状态。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for ShowOpsModelTuningTask
        :type request: :class:`huaweicloudsdkagentarts.v1.ShowOpsModelTuningTaskRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.ShowOpsModelTuningTaskResponse`
        """
        http_info = self._show_ops_model_tuning_task_http_info(request)
        return self._call_api(**http_info)

    def show_ops_model_tuning_task_invoker(self, request):
        http_info = self._show_ops_model_tuning_task_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _show_ops_model_tuning_task_http_info(cls, request):
        http_info = {
            "method": "GET",
            "resource_path": "/v1/ops/model-tuning-tasks/{task_id}",
            "request_type": request.__class__.__name__,
            "response_type": "ShowOpsModelTuningTaskResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'task_id' in local_var_params:
            path_params['task_id'] = local_var_params['task_id']

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def stop_ops_model_tuning_task(self, request):
        r"""停止模型优化任务

        本接口用于中断正在运行的训练任务。执行后将立刻中止算力消耗并释放底层的GPU/NPU资源，任务流转为停止状态。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for StopOpsModelTuningTask
        :type request: :class:`huaweicloudsdkagentarts.v1.StopOpsModelTuningTaskRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.StopOpsModelTuningTaskResponse`
        """
        http_info = self._stop_ops_model_tuning_task_http_info(request)
        return self._call_api(**http_info)

    def stop_ops_model_tuning_task_invoker(self, request):
        http_info = self._stop_ops_model_tuning_task_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _stop_ops_model_tuning_task_http_info(cls, request):
        http_info = {
            "method": "POST",
            "resource_path": "/v1/ops/model-tuning-tasks/{task_id}/stop",
            "request_type": request.__class__.__name__,
            "response_type": "StopOpsModelTuningTaskResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'task_id' in local_var_params:
            path_params['task_id'] = local_var_params['task_id']

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def update_ops_model_tuning_task(self, request):
        r"""修改模型优化任务

        本接口用于更新指定任务的具体配置。为确保训练逻辑与数据的一致性，系统严格限制仅处于“draft（草稿）”状态的任务才允许被修改。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for UpdateOpsModelTuningTask
        :type request: :class:`huaweicloudsdkagentarts.v1.UpdateOpsModelTuningTaskRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.UpdateOpsModelTuningTaskResponse`
        """
        http_info = self._update_ops_model_tuning_task_http_info(request)
        return self._call_api(**http_info)

    def update_ops_model_tuning_task_invoker(self, request):
        http_info = self._update_ops_model_tuning_task_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _update_ops_model_tuning_task_http_info(cls, request):
        http_info = {
            "method": "PUT",
            "resource_path": "/v1/ops/model-tuning-tasks/{task_id}",
            "request_type": request.__class__.__name__,
            "response_type": "UpdateOpsModelTuningTaskResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'task_id' in local_var_params:
            path_params['task_id'] = local_var_params['task_id']

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if 'body' in local_var_params:
            body = local_var_params['body']
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def show_ops_evaluation_quota(self, request):
        r"""查询配额维度的免费配额和总配额信息

        该接口用于查询配额维度的免费配额和总配额信息。
        适用场景：
        - 查询评测任务或合成任务的免费配额使用情况。
        - 查询指定配额维度的总配额限制和已用数量。
        - 不传type参数时，返回所有7个配额维度的信息。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for ShowOpsEvaluationQuota
        :type request: :class:`huaweicloudsdkagentarts.v1.ShowOpsEvaluationQuotaRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.ShowOpsEvaluationQuotaResponse`
        """
        http_info = self._show_ops_evaluation_quota_http_info(request)
        return self._call_api(**http_info)

    def show_ops_evaluation_quota_invoker(self, request):
        http_info = self._show_ops_evaluation_quota_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _show_ops_evaluation_quota_http_info(cls, request):
        http_info = {
            "method": "GET",
            "resource_path": "/v1/ops/evaluation-quotas",
            "request_type": request.__class__.__name__,
            "response_type": "ShowOpsEvaluationQuotaResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}

        query_params = []
        if 'type' in local_var_params:
            query_params.append(('type', local_var_params['type']))

        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def show_ops_quota(self, request):
        r"""获取当前项目的配额

        该接口用于获取当前项目的配额信息，支持查询各类任务的数量上限和剩余配额，适用于资源管理和容量规划的场景。
        适用场景：
        - 任务创建前查询当前项目的资源限制和剩余容量，避免因配额不足导致任务创建失败。
        - 查看各类任务的已用配额和总量，掌握项目的资源消耗状况。
        - 当配额接近上限时，通过查询结果进行容量规划和预警。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for ShowOpsQuota
        :type request: :class:`huaweicloudsdkagentarts.v1.ShowOpsQuotaRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.ShowOpsQuotaResponse`
        """
        http_info = self._show_ops_quota_http_info(request)
        return self._call_api(**http_info)

    def show_ops_quota_invoker(self, request):
        http_info = self._show_ops_quota_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _show_ops_quota_http_info(cls, request):
        http_info = {
            "method": "GET",
            "resource_path": "/v1/ops/quotas",
            "request_type": request.__class__.__name__,
            "response_type": "ShowOpsQuotaResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}

        query_params = []
        if 'task_type' in local_var_params:
            query_params.append(('task_type', local_var_params['task_type']))

        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def batch_add_ops_evaluation_task_custom_label_values(self, request):
        r"""批量添加评估任务的自定义标签值

        该接口用于批量添加评估任务的自定义标签值，支持为多个数据项设置标签值，适用于数据标注和分类管理的场景。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for BatchAddOpsEvaluationTaskCustomLabelValues
        :type request: :class:`huaweicloudsdkagentarts.v1.BatchAddOpsEvaluationTaskCustomLabelValuesRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.BatchAddOpsEvaluationTaskCustomLabelValuesResponse`
        """
        http_info = self._batch_add_ops_evaluation_task_custom_label_values_http_info(request)
        return self._call_api(**http_info)

    def batch_add_ops_evaluation_task_custom_label_values_invoker(self, request):
        http_info = self._batch_add_ops_evaluation_task_custom_label_values_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _batch_add_ops_evaluation_task_custom_label_values_http_info(cls, request):
        http_info = {
            "method": "POST",
            "resource_path": "/v1/ops/evaluation-tasks/{task_id}/custom-labels-values",
            "request_type": request.__class__.__name__,
            "response_type": "BatchAddOpsEvaluationTaskCustomLabelValuesResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'task_id' in local_var_params:
            path_params['task_id'] = local_var_params['task_id']

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if 'body' in local_var_params:
            body = local_var_params['body']
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def batch_add_ops_evaluation_task_custom_labels(self, request):
        r"""添加评估任务自定义标签

        该接口用于为评估任务添加自定义标签，支持批量添加多个标签类型，适用于任务分类管理和数据标记的场景。
        适用场景：
        - 为评估任务添加新的分类标记和特征标签。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for BatchAddOpsEvaluationTaskCustomLabels
        :type request: :class:`huaweicloudsdkagentarts.v1.BatchAddOpsEvaluationTaskCustomLabelsRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.BatchAddOpsEvaluationTaskCustomLabelsResponse`
        """
        http_info = self._batch_add_ops_evaluation_task_custom_labels_http_info(request)
        return self._call_api(**http_info)

    def batch_add_ops_evaluation_task_custom_labels_invoker(self, request):
        http_info = self._batch_add_ops_evaluation_task_custom_labels_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _batch_add_ops_evaluation_task_custom_labels_http_info(cls, request):
        http_info = {
            "method": "POST",
            "resource_path": "/v1/ops/evaluation-tasks/{task_id}/custom-labels",
            "request_type": request.__class__.__name__,
            "response_type": "BatchAddOpsEvaluationTaskCustomLabelsResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'task_id' in local_var_params:
            path_params['task_id'] = local_var_params['task_id']

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if 'body' in local_var_params:
            body = local_var_params['body']
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def batch_delete_ops_evaluation_tasks(self, request):
        r"""批量删除任务

        该接口用于批量删除指定的评估任务，支持一次性删除多个任务，批量返回删除结果，适用于任务清理的场景。
        适用场景：
        - 清理不再需要的历史评估任务。
        - 批量删除测试或错误创建的任务。
        - 管理项目中的任务列表以保持系统整洁。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for BatchDeleteOpsEvaluationTasks
        :type request: :class:`huaweicloudsdkagentarts.v1.BatchDeleteOpsEvaluationTasksRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.BatchDeleteOpsEvaluationTasksResponse`
        """
        http_info = self._batch_delete_ops_evaluation_tasks_http_info(request)
        return self._call_api(**http_info)

    def batch_delete_ops_evaluation_tasks_invoker(self, request):
        http_info = self._batch_delete_ops_evaluation_tasks_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _batch_delete_ops_evaluation_tasks_http_info(cls, request):
        http_info = {
            "method": "DELETE",
            "resource_path": "/v1/ops/evaluation-tasks",
            "request_type": request.__class__.__name__,
            "response_type": "BatchDeleteOpsEvaluationTasksResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if 'body' in local_var_params:
            body = local_var_params['body']
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def batch_update_ops_evaluation_task_custom_label_values(self, request):
        r"""更新评估任务的自定义标签值

        该接口用于批量更新评估任务的自定义标签值，支持修改现有标签值的标注内容。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for BatchUpdateOpsEvaluationTaskCustomLabelValues
        :type request: :class:`huaweicloudsdkagentarts.v1.BatchUpdateOpsEvaluationTaskCustomLabelValuesRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.BatchUpdateOpsEvaluationTaskCustomLabelValuesResponse`
        """
        http_info = self._batch_update_ops_evaluation_task_custom_label_values_http_info(request)
        return self._call_api(**http_info)

    def batch_update_ops_evaluation_task_custom_label_values_invoker(self, request):
        http_info = self._batch_update_ops_evaluation_task_custom_label_values_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _batch_update_ops_evaluation_task_custom_label_values_http_info(cls, request):
        http_info = {
            "method": "PUT",
            "resource_path": "/v1/ops/evaluation-tasks/{task_id}/custom-labels-values",
            "request_type": request.__class__.__name__,
            "response_type": "BatchUpdateOpsEvaluationTaskCustomLabelValuesResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'task_id' in local_var_params:
            path_params['task_id'] = local_var_params['task_id']

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if 'body' in local_var_params:
            body = local_var_params['body']
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def check_ops_evaluation_task_name(self, request):
        r"""检查新建评估任务名称是否存在

        该接口用于检查指定的评估任务名称是否已存在，返回名称唯一性验证结果，适用于创建新任务前验证任务名称可用性的场景。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for CheckOpsEvaluationTaskName
        :type request: :class:`huaweicloudsdkagentarts.v1.CheckOpsEvaluationTaskNameRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.CheckOpsEvaluationTaskNameResponse`
        """
        http_info = self._check_ops_evaluation_task_name_http_info(request)
        return self._call_api(**http_info)

    def check_ops_evaluation_task_name_invoker(self, request):
        http_info = self._check_ops_evaluation_task_name_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _check_ops_evaluation_task_name_http_info(cls, request):
        http_info = {
            "method": "GET",
            "resource_path": "/v1/ops/evaluation-tasks/name/check",
            "request_type": request.__class__.__name__,
            "response_type": "CheckOpsEvaluationTaskNameResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}

        query_params = []
        if 'task_name' in local_var_params:
            query_params.append(('task_name', local_var_params['task_name']))

        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def create_ops_evaluation_task(self, request):
        r"""创建评估任务

        该接口用于创建新的评估任务，支持离线和在线评估模式，灵活配置评估参数和数据源，适用于各类模型评估和数据质量验证的场景。
        适用场景：
        - 启动新的离线评估任务进行模型质量测试。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for CreateOpsEvaluationTask
        :type request: :class:`huaweicloudsdkagentarts.v1.CreateOpsEvaluationTaskRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.CreateOpsEvaluationTaskResponse`
        """
        http_info = self._create_ops_evaluation_task_http_info(request)
        return self._call_api(**http_info)

    def create_ops_evaluation_task_invoker(self, request):
        http_info = self._create_ops_evaluation_task_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _create_ops_evaluation_task_http_info(cls, request):
        http_info = {
            "method": "POST",
            "resource_path": "/v1/ops/evaluation-tasks",
            "request_type": request.__class__.__name__,
            "response_type": "CreateOpsEvaluationTaskResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if 'body' in local_var_params:
            body = local_var_params['body']
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def delete_ops_evaluation_task_custom_label_values(self, request):
        r"""删除评估任务自定义标签值

        该接口用于删除评估任务的自定义标签值，支持批量移除指定标签项。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for DeleteOpsEvaluationTaskCustomLabelValues
        :type request: :class:`huaweicloudsdkagentarts.v1.DeleteOpsEvaluationTaskCustomLabelValuesRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.DeleteOpsEvaluationTaskCustomLabelValuesResponse`
        """
        http_info = self._delete_ops_evaluation_task_custom_label_values_http_info(request)
        return self._call_api(**http_info)

    def delete_ops_evaluation_task_custom_label_values_invoker(self, request):
        http_info = self._delete_ops_evaluation_task_custom_label_values_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _delete_ops_evaluation_task_custom_label_values_http_info(cls, request):
        http_info = {
            "method": "DELETE",
            "resource_path": "/v1/ops/evaluation-tasks/{task_id}/custom-labels-values",
            "request_type": request.__class__.__name__,
            "response_type": "DeleteOpsEvaluationTaskCustomLabelValuesResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'task_id' in local_var_params:
            path_params['task_id'] = local_var_params['task_id']

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if 'body' in local_var_params:
            body = local_var_params['body']
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def delete_ops_evaluation_task_custom_labels(self, request):
        r"""删除评估任务自定义标签

        该接口用于删除评估任务的指定自定义标签，支持移除不需要的标签项，适用于标签管理和数据清理的场景。
        适用场景：
        - 清理评估任务中不再使用的标签项。
        - 调整评估数据的分类和标记。
        - 优化标签结构以提高数据管理效率。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for DeleteOpsEvaluationTaskCustomLabels
        :type request: :class:`huaweicloudsdkagentarts.v1.DeleteOpsEvaluationTaskCustomLabelsRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.DeleteOpsEvaluationTaskCustomLabelsResponse`
        """
        http_info = self._delete_ops_evaluation_task_custom_labels_http_info(request)
        return self._call_api(**http_info)

    def delete_ops_evaluation_task_custom_labels_invoker(self, request):
        http_info = self._delete_ops_evaluation_task_custom_labels_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _delete_ops_evaluation_task_custom_labels_http_info(cls, request):
        http_info = {
            "method": "DELETE",
            "resource_path": "/v1/ops/evaluation-tasks/{task_id}/custom-labels/{label_id}",
            "request_type": request.__class__.__name__,
            "response_type": "DeleteOpsEvaluationTaskCustomLabelsResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'task_id' in local_var_params:
            path_params['task_id'] = local_var_params['task_id']
        if 'label_id' in local_var_params:
            path_params['label_id'] = local_var_params['label_id']

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def generate_ops_multimodal_upload_url(self, request):
        r"""获取多模态文件上传地址

        该接口用于生成OBS预签名上传链接和对应的OBS路径，供用户上传多模态文件（如PPT等）。
        用户使用返回的上传链接将文件上传至OBS后，可在细粒度评估接口中传入OBS路径进行评估。
        **约束限制：**
        - 同一用户未使用的上传链接数量上限为5个。
        - 上传链接有效期为15分钟。
        - 单个文件大小上限100MB。
        - file_suffix仅支持ppt和pptx。
        **典型应用场景：**
        用户在使用PPT整体质量评估器进行评估前，先调用该接口获取上传地址，将PPT文件上传至OBS，然后在细粒度评估接口中传入OBS路径完成评估。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for GenerateOpsMultimodalUploadUrl
        :type request: :class:`huaweicloudsdkagentarts.v1.GenerateOpsMultimodalUploadUrlRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.GenerateOpsMultimodalUploadUrlResponse`
        """
        http_info = self._generate_ops_multimodal_upload_url_http_info(request)
        return self._call_api(**http_info)

    def generate_ops_multimodal_upload_url_invoker(self, request):
        http_info = self._generate_ops_multimodal_upload_url_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _generate_ops_multimodal_upload_url_http_info(cls, request):
        http_info = {
            "method": "POST",
            "resource_path": "/v1/ops/evaluation-multimodal-upload-url",
            "request_type": request.__class__.__name__,
            "response_type": "GenerateOpsMultimodalUploadUrlResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if 'body' in local_var_params:
            body = local_var_params['body']
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def list_ops_evaluation_task_custom_label_values(self, request):
        r"""查询评估任务的自定义标签值

        该接口用于查询评估任务的自定义标签值，支持按标签ID和项目ID进行过滤查询，适用于标签数据查询和分析的场景。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for ListOpsEvaluationTaskCustomLabelValues
        :type request: :class:`huaweicloudsdkagentarts.v1.ListOpsEvaluationTaskCustomLabelValuesRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.ListOpsEvaluationTaskCustomLabelValuesResponse`
        """
        http_info = self._list_ops_evaluation_task_custom_label_values_http_info(request)
        return self._call_api(**http_info)

    def list_ops_evaluation_task_custom_label_values_invoker(self, request):
        http_info = self._list_ops_evaluation_task_custom_label_values_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _list_ops_evaluation_task_custom_label_values_http_info(cls, request):
        http_info = {
            "method": "GET",
            "resource_path": "/v1/ops/evaluation-tasks/{task_id}/custom-labels-values",
            "request_type": request.__class__.__name__,
            "response_type": "ListOpsEvaluationTaskCustomLabelValuesResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'task_id' in local_var_params:
            path_params['task_id'] = local_var_params['task_id']

        query_params = []
        if 'tag_id' in local_var_params:
            query_params.append(('tag_id', local_var_params['tag_id']))
        if 'item_id' in local_var_params:
            query_params.append(('item_id', local_var_params['item_id']))
        if 'offset' in local_var_params:
            query_params.append(('offset', local_var_params['offset']))
        if 'limit' in local_var_params:
            query_params.append(('limit', local_var_params['limit']))

        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def list_ops_evaluation_task_custom_labels(self, request):
        r"""查询评估任务的自定义标签列表

        该接口用于查询评估任务的所有自定义标签，返回标签ID、类型、创建时间等详细信息，支持分页查询和筛选，适用于标签管理和查询的场景。
        适用场景：
        - 查看评估任务使用的所有分类标记。
        - 分析自定义标签的使用情况和分布特征。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for ListOpsEvaluationTaskCustomLabels
        :type request: :class:`huaweicloudsdkagentarts.v1.ListOpsEvaluationTaskCustomLabelsRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.ListOpsEvaluationTaskCustomLabelsResponse`
        """
        http_info = self._list_ops_evaluation_task_custom_labels_http_info(request)
        return self._call_api(**http_info)

    def list_ops_evaluation_task_custom_labels_invoker(self, request):
        http_info = self._list_ops_evaluation_task_custom_labels_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _list_ops_evaluation_task_custom_labels_http_info(cls, request):
        http_info = {
            "method": "GET",
            "resource_path": "/v1/ops/evaluation-tasks/{task_id}/custom-labels",
            "request_type": request.__class__.__name__,
            "response_type": "ListOpsEvaluationTaskCustomLabelsResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'task_id' in local_var_params:
            path_params['task_id'] = local_var_params['task_id']

        query_params = []
        if 'offset' in local_var_params:
            query_params.append(('offset', local_var_params['offset']))
        if 'limit' in local_var_params:
            query_params.append(('limit', local_var_params['limit']))

        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def list_ops_evaluation_task_results(self, request):
        r"""查看任务评估结果

        该接口用于获取评估任务的详细评估结果，包括各项评估指标的分数、用时和详细信息，适用于任务结果分析和质量评估的场景。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for ListOpsEvaluationTaskResults
        :type request: :class:`huaweicloudsdkagentarts.v1.ListOpsEvaluationTaskResultsRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.ListOpsEvaluationTaskResultsResponse`
        """
        http_info = self._list_ops_evaluation_task_results_http_info(request)
        return self._call_api(**http_info)

    def list_ops_evaluation_task_results_invoker(self, request):
        http_info = self._list_ops_evaluation_task_results_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _list_ops_evaluation_task_results_http_info(cls, request):
        http_info = {
            "method": "POST",
            "resource_path": "/v1/ops/evaluation-tasks/{task_id}/results",
            "request_type": request.__class__.__name__,
            "response_type": "ListOpsEvaluationTaskResultsResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'task_id' in local_var_params:
            path_params['task_id'] = local_var_params['task_id']

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if 'body' in local_var_params:
            body = local_var_params['body']
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def list_ops_evaluation_tasks(self, request):
        r"""查看评估任务列表

        该接口用于获取评估任务列表信息，支持条件筛选和分页查询，返回任务的基本信息和执行状态，适用于任务管理和监控的场景。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for ListOpsEvaluationTasks
        :type request: :class:`huaweicloudsdkagentarts.v1.ListOpsEvaluationTasksRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.ListOpsEvaluationTasksResponse`
        """
        http_info = self._list_ops_evaluation_tasks_http_info(request)
        return self._call_api(**http_info)

    def list_ops_evaluation_tasks_invoker(self, request):
        http_info = self._list_ops_evaluation_tasks_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _list_ops_evaluation_tasks_http_info(cls, request):
        http_info = {
            "method": "POST",
            "resource_path": "/v1/ops/evaluation-tasks/list",
            "request_type": request.__class__.__name__,
            "response_type": "ListOpsEvaluationTasksResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if 'body' in local_var_params:
            body = local_var_params['body']
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def show_ops_evaluation_task(self, request):
        r"""查看评估任务详情

        该接口用于获取评估任务的详细信息，包括任务配置、状态、统计结果等完整信息，适用于任务详情查看的场景。
        适用场景：
        - 查看评估任务的完整配置和执行状态。
        - 分析任务运行过程中的性能和结果统计信息。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for ShowOpsEvaluationTask
        :type request: :class:`huaweicloudsdkagentarts.v1.ShowOpsEvaluationTaskRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.ShowOpsEvaluationTaskResponse`
        """
        http_info = self._show_ops_evaluation_task_http_info(request)
        return self._call_api(**http_info)

    def show_ops_evaluation_task_invoker(self, request):
        http_info = self._show_ops_evaluation_task_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _show_ops_evaluation_task_http_info(cls, request):
        http_info = {
            "method": "GET",
            "resource_path": "/v1/ops/evaluation-tasks/{task_id}",
            "request_type": request.__class__.__name__,
            "response_type": "ShowOpsEvaluationTaskResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'task_id' in local_var_params:
            path_params['task_id'] = local_var_params['task_id']

        query_params = []
        if 'name' in local_var_params:
            query_params.append(('name', local_var_params['name']))

        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def show_ops_evaluation_task_charts_labels_distribution(self, request):
        r"""统计一个任务的所有自定义标签的标签项分布

        该接口用于统计评估任务中自定义标签的分布情况，支持文本标签和布尔标签的分类统计，适用于数据特征分析和标签管理的场景。
                适用场景：
                - 分析评估数据中标签的分布特征和规律。
                - 自定义标签的使用频率和覆盖范围。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for ShowOpsEvaluationTaskChartsLabelsDistribution
        :type request: :class:`huaweicloudsdkagentarts.v1.ShowOpsEvaluationTaskChartsLabelsDistributionRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.ShowOpsEvaluationTaskChartsLabelsDistributionResponse`
        """
        http_info = self._show_ops_evaluation_task_charts_labels_distribution_http_info(request)
        return self._call_api(**http_info)

    def show_ops_evaluation_task_charts_labels_distribution_invoker(self, request):
        http_info = self._show_ops_evaluation_task_charts_labels_distribution_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _show_ops_evaluation_task_charts_labels_distribution_http_info(cls, request):
        http_info = {
            "method": "GET",
            "resource_path": "/v1/ops/evaluation-tasks/{task_id}/charts/tag-distribution",
            "request_type": request.__class__.__name__,
            "response_type": "ShowOpsEvaluationTaskChartsLabelsDistributionResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'task_id' in local_var_params:
            path_params['task_id'] = local_var_params['task_id']

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def show_ops_evaluation_task_charts_score_distribution(self, request):
        r"""统计每个任务的评估器得分分布

        该接口用于获取评估任务中各评估器的得分分布情况，统计不同分数区间的样本数量，适用于评估结果可视化分析的场景。
                适用场景：
                - 查看评估得分的分布特征和集中趋势。
                - 识别评估结果中高分和低分样本的比例。
                - 分析评估模型的评分一致性和区分度。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for ShowOpsEvaluationTaskChartsScoreDistribution
        :type request: :class:`huaweicloudsdkagentarts.v1.ShowOpsEvaluationTaskChartsScoreDistributionRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.ShowOpsEvaluationTaskChartsScoreDistributionResponse`
        """
        http_info = self._show_ops_evaluation_task_charts_score_distribution_http_info(request)
        return self._call_api(**http_info)

    def show_ops_evaluation_task_charts_score_distribution_invoker(self, request):
        http_info = self._show_ops_evaluation_task_charts_score_distribution_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _show_ops_evaluation_task_charts_score_distribution_http_info(cls, request):
        http_info = {
            "method": "GET",
            "resource_path": "/v1/ops/evaluation-tasks/{task_id}/charts/score-distribution",
            "request_type": request.__class__.__name__,
            "response_type": "ShowOpsEvaluationTaskChartsScoreDistributionResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'task_id' in local_var_params:
            path_params['task_id'] = local_var_params['task_id']

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def show_ops_evaluation_task_charts_score_stats(self, request):
        r"""某个任务的所有评估器得分统计

        该接口用于获取指定评测任务中各评估维度的得分分布与汇总统计，通过聚合多个评估器的分值数据，生成反映模型各方面能力指标视图。
        适用场景：
        - 模型能力多维诊断：对比同一任务下不同评估器（如：逻辑性得分 vs 准确性得分）的统计表现，精准识别模型的优势与短板。
        - 评测结果横向对比：汇总多个评估因子的平均分、标准差等指标，为模型版本的择优准入提供数据支撑。
        - 质量分布趋势分析：通过得分统计识别评分异常区间（如：评分分布过于集中或离散），评估当前评测集难度与评估器判分逻辑的合理性。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for ShowOpsEvaluationTaskChartsScoreStats
        :type request: :class:`huaweicloudsdkagentarts.v1.ShowOpsEvaluationTaskChartsScoreStatsRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.ShowOpsEvaluationTaskChartsScoreStatsResponse`
        """
        http_info = self._show_ops_evaluation_task_charts_score_stats_http_info(request)
        return self._call_api(**http_info)

    def show_ops_evaluation_task_charts_score_stats_invoker(self, request):
        http_info = self._show_ops_evaluation_task_charts_score_stats_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _show_ops_evaluation_task_charts_score_stats_http_info(cls, request):
        http_info = {
            "method": "GET",
            "resource_path": "/v1/ops/evaluation-tasks/{task_id}/charts/score-stats",
            "request_type": request.__class__.__name__,
            "response_type": "ShowOpsEvaluationTaskChartsScoreStatsResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'task_id' in local_var_params:
            path_params['task_id'] = local_var_params['task_id']

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def show_ops_evaluation_task_charts_status(self, request):
        r"""获取任务的成功数和失败数

        该接口用于获取指定评测任务的执行状态分布统计，返回任务中各数据条目的成功与失败数量。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for ShowOpsEvaluationTaskChartsStatus
        :type request: :class:`huaweicloudsdkagentarts.v1.ShowOpsEvaluationTaskChartsStatusRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.ShowOpsEvaluationTaskChartsStatusResponse`
        """
        http_info = self._show_ops_evaluation_task_charts_status_http_info(request)
        return self._call_api(**http_info)

    def show_ops_evaluation_task_charts_status_invoker(self, request):
        http_info = self._show_ops_evaluation_task_charts_status_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _show_ops_evaluation_task_charts_status_http_info(cls, request):
        http_info = {
            "method": "GET",
            "resource_path": "/v1/ops/evaluation-tasks/{task_id}/charts/status",
            "request_type": request.__class__.__name__,
            "response_type": "ShowOpsEvaluationTaskChartsStatusResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'task_id' in local_var_params:
            path_params['task_id'] = local_var_params['task_id']

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def show_ops_evaluation_tasks_charts_compare_result(self, request):
        r"""获取评估任务统计结果

        该接口用于统计不同评估任务的对比结果报告，包含评估器得分情况、得分概览、任务消耗总token统计，适用于数据特征分析和评估任务管理的场景。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for ShowOpsEvaluationTasksChartsCompareResult
        :type request: :class:`huaweicloudsdkagentarts.v1.ShowOpsEvaluationTasksChartsCompareResultRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.ShowOpsEvaluationTasksChartsCompareResultResponse`
        """
        http_info = self._show_ops_evaluation_tasks_charts_compare_result_http_info(request)
        return self._call_api(**http_info)

    def show_ops_evaluation_tasks_charts_compare_result_invoker(self, request):
        http_info = self._show_ops_evaluation_tasks_charts_compare_result_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _show_ops_evaluation_tasks_charts_compare_result_http_info(cls, request):
        http_info = {
            "method": "GET",
            "resource_path": "/v1/ops/evaluation-tasks/{task_id}/statistic-comparisons",
            "request_type": request.__class__.__name__,
            "response_type": "ShowOpsEvaluationTasksChartsCompareResultResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'task_id' in local_var_params:
            path_params['task_id'] = local_var_params['task_id']

        query_params = []
        if 'task_ids' in local_var_params:
            query_params.append(('task_ids', local_var_params['task_ids']))

        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def show_ops_evaluation_tasks_compare_result(self, request):
        r"""获取评估任务对比结果

        该接口用于统计不同评估任务的对比结果，包含每个任务在每个评估器的得分情况、每个评估器得分、任务状态、任务耗时、任务消耗总token，适用于数据特征分析和评估任务管理的场景。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for ShowOpsEvaluationTasksCompareResult
        :type request: :class:`huaweicloudsdkagentarts.v1.ShowOpsEvaluationTasksCompareResultRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.ShowOpsEvaluationTasksCompareResultResponse`
        """
        http_info = self._show_ops_evaluation_tasks_compare_result_http_info(request)
        return self._call_api(**http_info)

    def show_ops_evaluation_tasks_compare_result_invoker(self, request):
        http_info = self._show_ops_evaluation_tasks_compare_result_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _show_ops_evaluation_tasks_compare_result_http_info(cls, request):
        http_info = {
            "method": "GET",
            "resource_path": "/v1/ops/evaluation-tasks/{task_id}/result-comparisons",
            "request_type": request.__class__.__name__,
            "response_type": "ShowOpsEvaluationTasksCompareResultResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'task_id' in local_var_params:
            path_params['task_id'] = local_var_params['task_id']

        query_params = []
        if 'task_ids' in local_var_params:
            query_params.append(('task_ids', local_var_params['task_ids']))
        if 'offset' in local_var_params:
            query_params.append(('offset', local_var_params['offset']))
        if 'limit' in local_var_params:
            query_params.append(('limit', local_var_params['limit']))

        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def stop_ops_evaluation_task(self, request):
        r"""暂停评估任务

        该接口用于暂停正在运行的评估任务，支持临时任务执行控制，适用于任务调度的场景。
        适用场景：
        - 暂停长时间运行的评估任务以释放资源。
        - 在发现问题时临时停止任务执行。
        - 调整任务执行优先级和时间安排。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for StopOpsEvaluationTask
        :type request: :class:`huaweicloudsdkagentarts.v1.StopOpsEvaluationTaskRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.StopOpsEvaluationTaskResponse`
        """
        http_info = self._stop_ops_evaluation_task_http_info(request)
        return self._call_api(**http_info)

    def stop_ops_evaluation_task_invoker(self, request):
        http_info = self._stop_ops_evaluation_task_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _stop_ops_evaluation_task_http_info(cls, request):
        http_info = {
            "method": "PUT",
            "resource_path": "/v1/ops/evaluation-tasks/{task_id}",
            "request_type": request.__class__.__name__,
            "response_type": "StopOpsEvaluationTaskResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'task_id' in local_var_params:
            path_params['task_id'] = local_var_params['task_id']

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def update_ops_evaluation_task_result(self, request):
        r"""校正评估结果

        该接口用于对已生成的自动化评估结果执行人工校正，允许通过更新得分与修正理由来覆盖评价，确保最终评测结论的客观性与权威性。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for UpdateOpsEvaluationTaskResult
        :type request: :class:`huaweicloudsdkagentarts.v1.UpdateOpsEvaluationTaskResultRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.UpdateOpsEvaluationTaskResultResponse`
        """
        http_info = self._update_ops_evaluation_task_result_http_info(request)
        return self._call_api(**http_info)

    def update_ops_evaluation_task_result_invoker(self, request):
        http_info = self._update_ops_evaluation_task_result_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _update_ops_evaluation_task_result_http_info(cls, request):
        http_info = {
            "method": "PUT",
            "resource_path": "/v1/ops/evaluation-tasks/{task_id}/results/correction",
            "request_type": request.__class__.__name__,
            "response_type": "UpdateOpsEvaluationTaskResultResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'task_id' in local_var_params:
            path_params['task_id'] = local_var_params['task_id']

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if 'body' in local_var_params:
            body = local_var_params['body']
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def debug_ops_third_party_agent(self, request):
        r"""调试三方托管智能体

        该接口用于调试三方托管智能体或智能体运行时，向Agent发送测试请求，验证调用配置的正确性。调试成功后，配置自动保存至数据库并记录调试状态。三方智能体的身份信息（ID、名称）从可观测服务获取，调用参数（API地址、鉴权、请求参数、响应模式等）由评估服务管理并持久化存储。
        适用场景：
        - 配置验证：在创建评估任务前，验证三方智能体或智能体运行时的调用配置是否正确。
        - 连通性测试：测试Agent是否可正常访问和响应。
        - 配置保存：调试成功后自动保存配置，后续创建评估任务时可直接引用。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for DebugOpsThirdPartyAgent
        :type request: :class:`huaweicloudsdkagentarts.v1.DebugOpsThirdPartyAgentRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.DebugOpsThirdPartyAgentResponse`
        """
        http_info = self._debug_ops_third_party_agent_http_info(request)
        return self._call_api(**http_info)

    def debug_ops_third_party_agent_invoker(self, request):
        http_info = self._debug_ops_third_party_agent_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _debug_ops_third_party_agent_http_info(cls, request):
        http_info = {
            "method": "POST",
            "resource_path": "/v1/ops/third-party-agents/{agent_id}/debug",
            "request_type": request.__class__.__name__,
            "response_type": "DebugOpsThirdPartyAgentResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'agent_id' in local_var_params:
            path_params['agent_id'] = local_var_params['agent_id']

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if 'body' in local_var_params:
            body = local_var_params['body']
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def list_ops_third_party_agents(self, request):
        r"""获取三方托管智能体列表

        该接口用于分页获取三方托管智能体和智能体运行时的配置列表，包含基本信息和调试状态。
        适用场景：
        - 列表查询：查看租户下所有已配置的三方智能体和智能体运行时。
        - 筛选查询：按类型（third_party_agent/agent_runtime）筛选。
        - 确认调试状态：查看各智能体的调试状态，确认是否可用于创建评估任务。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for ListOpsThirdPartyAgents
        :type request: :class:`huaweicloudsdkagentarts.v1.ListOpsThirdPartyAgentsRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.ListOpsThirdPartyAgentsResponse`
        """
        http_info = self._list_ops_third_party_agents_http_info(request)
        return self._call_api(**http_info)

    def list_ops_third_party_agents_invoker(self, request):
        http_info = self._list_ops_third_party_agents_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _list_ops_third_party_agents_http_info(cls, request):
        http_info = {
            "method": "GET",
            "resource_path": "/v1/ops/third-party-agents",
            "request_type": request.__class__.__name__,
            "response_type": "ListOpsThirdPartyAgentsResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}

        query_params = []
        if 'type' in local_var_params:
            query_params.append(('type', local_var_params['type']))
        if 'agent_type' in local_var_params:
            query_params.append(('agent_type', local_var_params['agent_type']))
        if 'agent_name' in local_var_params:
            query_params.append(('agent_name', local_var_params['agent_name']))

        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def show_ops_third_party_agent(self, request):
        r"""获取三方托管智能体配置

        该接口用于获取三方托管智能体的配置信息，包含调用参数和调试状态。配置信息在调试接口调用成功后自动保存至数据库。
        适用场景：
        - 查看配置：查看三方智能体已保存的调用配置信息。
        - 确认调试状态：确认三方智能体是否已调试通过，评估任务创建时需引用已调试通过的配置。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for ShowOpsThirdPartyAgent
        :type request: :class:`huaweicloudsdkagentarts.v1.ShowOpsThirdPartyAgentRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.ShowOpsThirdPartyAgentResponse`
        """
        http_info = self._show_ops_third_party_agent_http_info(request)
        return self._call_api(**http_info)

    def show_ops_third_party_agent_invoker(self, request):
        http_info = self._show_ops_third_party_agent_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _show_ops_third_party_agent_http_info(cls, request):
        http_info = {
            "method": "GET",
            "resource_path": "/v1/ops/third-party-agents/{agent_id}",
            "request_type": request.__class__.__name__,
            "response_type": "ShowOpsThirdPartyAgentResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'agent_id' in local_var_params:
            path_params['agent_id'] = local_var_params['agent_id']

        query_params = []
        if 'type' in local_var_params:
            query_params.append(('type', local_var_params['type']))

        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def create_ops_agent_observation(self, request):
        r"""将智能体信息同步至观测页面

        将智能体信息同步至观测页面
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for CreateOpsAgentObservation
        :type request: :class:`huaweicloudsdkagentarts.v1.CreateOpsAgentObservationRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.CreateOpsAgentObservationResponse`
        """
        http_info = self._create_ops_agent_observation_http_info(request)
        return self._call_api(**http_info)

    def create_ops_agent_observation_invoker(self, request):
        http_info = self._create_ops_agent_observation_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _create_ops_agent_observation_http_info(cls, request):
        http_info = {
            "method": "POST",
            "resource_path": "/v1/ops/observation/agents",
            "request_type": request.__class__.__name__,
            "response_type": "CreateOpsAgentObservationResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if 'body' in local_var_params:
            body = local_var_params['body']
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def delete_ops_agent_observation(self, request):
        r"""将智能体信息在观测页面删除

        将智能体信息在观测页面删除
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for DeleteOpsAgentObservation
        :type request: :class:`huaweicloudsdkagentarts.v1.DeleteOpsAgentObservationRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.DeleteOpsAgentObservationResponse`
        """
        http_info = self._delete_ops_agent_observation_http_info(request)
        return self._call_api(**http_info)

    def delete_ops_agent_observation_invoker(self, request):
        http_info = self._delete_ops_agent_observation_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _delete_ops_agent_observation_http_info(cls, request):
        http_info = {
            "method": "DELETE",
            "resource_path": "/v1/ops/observation/agents/{agent_id}",
            "request_type": request.__class__.__name__,
            "response_type": "DeleteOpsAgentObservationResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'agent_id' in local_var_params:
            path_params['agent_id'] = local_var_params['agent_id']

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def list_ops_agent_metric_label_values(self, request):
        r"""查询组件列表，包括工具，模型，skill列表

        查询组件列表，包括工具，模型，skill列表
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for ListOpsAgentMetricLabelValues
        :type request: :class:`huaweicloudsdkagentarts.v1.ListOpsAgentMetricLabelValuesRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.ListOpsAgentMetricLabelValuesResponse`
        """
        http_info = self._list_ops_agent_metric_label_values_http_info(request)
        return self._call_api(**http_info)

    def list_ops_agent_metric_label_values_invoker(self, request):
        http_info = self._list_ops_agent_metric_label_values_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _list_ops_agent_metric_label_values_http_info(cls, request):
        http_info = {
            "method": "POST",
            "resource_path": "/v1/ops/observation/agents/metric/label-values",
            "request_type": request.__class__.__name__,
            "response_type": "ListOpsAgentMetricLabelValuesResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if 'body' in local_var_params:
            body = local_var_params['body']
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def list_ops_agent_observation(self, request):
        r"""查询智能体列表

        查询智能体列表
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for ListOpsAgentObservation
        :type request: :class:`huaweicloudsdkagentarts.v1.ListOpsAgentObservationRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.ListOpsAgentObservationResponse`
        """
        http_info = self._list_ops_agent_observation_http_info(request)
        return self._call_api(**http_info)

    def list_ops_agent_observation_invoker(self, request):
        http_info = self._list_ops_agent_observation_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _list_ops_agent_observation_http_info(cls, request):
        http_info = {
            "method": "GET",
            "resource_path": "/v1/ops/observation/agents",
            "request_type": request.__class__.__name__,
            "response_type": "ListOpsAgentObservationResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}

        query_params = []
        if 'agent_id' in local_var_params:
            query_params.append(('agent_id', local_var_params['agent_id']))
        if 'page' in local_var_params:
            query_params.append(('page', local_var_params['page']))
        if 'page_size' in local_var_params:
            query_params.append(('page_size', local_var_params['page_size']))
        if 'agent_name' in local_var_params:
            query_params.append(('agent_name', local_var_params['agent_name']))
        if 'agent_type' in local_var_params:
            query_params.append(('agent_type', local_var_params['agent_type']))

        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def update_ops_agent_observation(self, request):
        r"""更新智能体信息

        更新智能体信息
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for UpdateOpsAgentObservation
        :type request: :class:`huaweicloudsdkagentarts.v1.UpdateOpsAgentObservationRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.UpdateOpsAgentObservationResponse`
        """
        http_info = self._update_ops_agent_observation_http_info(request)
        return self._call_api(**http_info)

    def update_ops_agent_observation_invoker(self, request):
        http_info = self._update_ops_agent_observation_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _update_ops_agent_observation_http_info(cls, request):
        http_info = {
            "method": "PUT",
            "resource_path": "/v1/ops/observation/agents/{agent_id}",
            "request_type": request.__class__.__name__,
            "response_type": "UpdateOpsAgentObservationResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'agent_id' in local_var_params:
            path_params['agent_id'] = local_var_params['agent_id']

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if 'body' in local_var_params:
            body = local_var_params['body']
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def list_ops_agent_log(self, request):
        r"""根据条件查询日志

        根据条件查询日志
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for ListOpsAgentLog
        :type request: :class:`huaweicloudsdkagentarts.v1.ListOpsAgentLogRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.ListOpsAgentLogResponse`
        """
        http_info = self._list_ops_agent_log_http_info(request)
        return self._call_api(**http_info)

    def list_ops_agent_log_invoker(self, request):
        http_info = self._list_ops_agent_log_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _list_ops_agent_log_http_info(cls, request):
        http_info = {
            "method": "GET",
            "resource_path": "/v1/ops/observation/agent/{agent_id}/log",
            "request_type": request.__class__.__name__,
            "response_type": "ListOpsAgentLogResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'agent_id' in local_var_params:
            path_params['agent_id'] = local_var_params['agent_id']

        query_params = []
        if 'start_time' in local_var_params:
            query_params.append(('start_time', local_var_params['start_time']))
        if 'end_time' in local_var_params:
            query_params.append(('end_time', local_var_params['end_time']))
        if 'trace_id' in local_var_params:
            query_params.append(('trace_id', local_var_params['trace_id']))
        if 'span_id' in local_var_params:
            query_params.append(('span_id', local_var_params['span_id']))
        if 'limit' in local_var_params:
            query_params.append(('limit', local_var_params['limit']))
        if 'scroll_id' in local_var_params:
            query_params.append(('scroll_id', local_var_params['scroll_id']))
        if 'keyword' in local_var_params:
            query_params.append(('keyword', local_var_params['keyword']))

        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def list_ops_agent_runt_log(self, request):
        r"""查询agentRun的日志

        查询agentRun的日志
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for ListOpsAgentRuntLog
        :type request: :class:`huaweicloudsdkagentarts.v1.ListOpsAgentRuntLogRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.ListOpsAgentRuntLogResponse`
        """
        http_info = self._list_ops_agent_runt_log_http_info(request)
        return self._call_api(**http_info)

    def list_ops_agent_runt_log_invoker(self, request):
        http_info = self._list_ops_agent_runt_log_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _list_ops_agent_runt_log_http_info(cls, request):
        http_info = {
            "method": "GET",
            "resource_path": "/v1/ops/observation/agent-run/{agent_run_id}/log",
            "request_type": request.__class__.__name__,
            "response_type": "ListOpsAgentRuntLogResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'agent_run_id' in local_var_params:
            path_params['agent_run_id'] = local_var_params['agent_run_id']

        query_params = []
        if 'log_type' in local_var_params:
            query_params.append(('log_type', local_var_params['log_type']))
        if 'resource_type' in local_var_params:
            query_params.append(('resource_type', local_var_params['resource_type']))
        if 'user_id' in local_var_params:
            query_params.append(('user_id', local_var_params['user_id']))
        if 'start_time' in local_var_params:
            query_params.append(('start_time', local_var_params['start_time']))
        if 'end_time' in local_var_params:
            query_params.append(('end_time', local_var_params['end_time']))
        if 'limit' in local_var_params:
            query_params.append(('limit', local_var_params['limit']))
        if 'scroll_id' in local_var_params:
            query_params.append(('scroll_id', local_var_params['scroll_id']))
        if 'keyword' in local_var_params:
            query_params.append(('keyword', local_var_params['keyword']))
        if 'line_num' in local_var_params:
            query_params.append(('line_num', local_var_params['line_num']))
        if 'is_desc' in local_var_params:
            query_params.append(('is_desc', local_var_params['is_desc']))

        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def list_ops_agent_span_metric(self, request):
        r"""查询调用链span指标

        查询调用链span指标
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for ListOpsAgentSpanMetric
        :type request: :class:`huaweicloudsdkagentarts.v1.ListOpsAgentSpanMetricRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.ListOpsAgentSpanMetricResponse`
        """
        http_info = self._list_ops_agent_span_metric_http_info(request)
        return self._call_api(**http_info)

    def list_ops_agent_span_metric_invoker(self, request):
        http_info = self._list_ops_agent_span_metric_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _list_ops_agent_span_metric_http_info(cls, request):
        http_info = {
            "method": "GET",
            "resource_path": "/v1/ops/observation/agent/{agent_id}/span/{span_name}/metrics",
            "request_type": request.__class__.__name__,
            "response_type": "ListOpsAgentSpanMetricResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'agent_id' in local_var_params:
            path_params['agent_id'] = local_var_params['agent_id']
        if 'span_name' in local_var_params:
            path_params['span_name'] = local_var_params['span_name']

        query_params = []
        if 'span_time' in local_var_params:
            query_params.append(('span_time', local_var_params['span_time']))

        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def show_ops_agent_metric(self, request):
        r"""查询时间范围内智能体的总数、草稿数、发布态数

        查询时间范围内智能体的总数、草稿数、发布态数
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for ShowOpsAgentMetric
        :type request: :class:`huaweicloudsdkagentarts.v1.ShowOpsAgentMetricRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.ShowOpsAgentMetricResponse`
        """
        http_info = self._show_ops_agent_metric_http_info(request)
        return self._call_api(**http_info)

    def show_ops_agent_metric_invoker(self, request):
        http_info = self._show_ops_agent_metric_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _show_ops_agent_metric_http_info(cls, request):
        http_info = {
            "method": "GET",
            "resource_path": "/v1/ops/observation/agents/metric",
            "request_type": request.__class__.__name__,
            "response_type": "ShowOpsAgentMetricResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}

        query_params = []
        if 'start_time' in local_var_params:
            query_params.append(('start_time', local_var_params['start_time']))
        if 'end_time' in local_var_params:
            query_params.append(('end_time', local_var_params['end_time']))

        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def show_ops_agent_metric_gauge(self, request):
        r"""查询指标的数据

        查询单个指标的仪表盘接口
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for ShowOpsAgentMetricGauge
        :type request: :class:`huaweicloudsdkagentarts.v1.ShowOpsAgentMetricGaugeRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.ShowOpsAgentMetricGaugeResponse`
        """
        http_info = self._show_ops_agent_metric_gauge_http_info(request)
        return self._call_api(**http_info)

    def show_ops_agent_metric_gauge_invoker(self, request):
        http_info = self._show_ops_agent_metric_gauge_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _show_ops_agent_metric_gauge_http_info(cls, request):
        http_info = {
            "method": "POST",
            "resource_path": "/v1/ops/observation/agents/metric/gauge",
            "request_type": request.__class__.__name__,
            "response_type": "ShowOpsAgentMetricGaugeResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if 'body' in local_var_params:
            body = local_var_params['body']
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def show_ops_agent_metric_top_n(self, request):
        r"""查询指标的topN

        查询单个指标的topN接口
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for ShowOpsAgentMetricTopN
        :type request: :class:`huaweicloudsdkagentarts.v1.ShowOpsAgentMetricTopNRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.ShowOpsAgentMetricTopNResponse`
        """
        http_info = self._show_ops_agent_metric_top_n_http_info(request)
        return self._call_api(**http_info)

    def show_ops_agent_metric_top_n_invoker(self, request):
        http_info = self._show_ops_agent_metric_top_n_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _show_ops_agent_metric_top_n_http_info(cls, request):
        http_info = {
            "method": "POST",
            "resource_path": "/v1/ops/observation/agents/metric/topn",
            "request_type": request.__class__.__name__,
            "response_type": "ShowOpsAgentMetricTopNResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if 'body' in local_var_params:
            body = local_var_params['body']
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def show_ops_agent_metric_trend(self, request):
        r"""查询指标趋势图

        查询某个指标的趋势图接口
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for ShowOpsAgentMetricTrend
        :type request: :class:`huaweicloudsdkagentarts.v1.ShowOpsAgentMetricTrendRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.ShowOpsAgentMetricTrendResponse`
        """
        http_info = self._show_ops_agent_metric_trend_http_info(request)
        return self._call_api(**http_info)

    def show_ops_agent_metric_trend_invoker(self, request):
        http_info = self._show_ops_agent_metric_trend_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _show_ops_agent_metric_trend_http_info(cls, request):
        http_info = {
            "method": "POST",
            "resource_path": "/v1/ops/observation/agents/metric/trend",
            "request_type": request.__class__.__name__,
            "response_type": "ShowOpsAgentMetricTrendResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if 'body' in local_var_params:
            body = local_var_params['body']
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def list_ops_session(self, request):
        r"""查询会话列表

        查询会话列表
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for ListOpsSession
        :type request: :class:`huaweicloudsdkagentarts.v1.ListOpsSessionRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.ListOpsSessionResponse`
        """
        http_info = self._list_ops_session_http_info(request)
        return self._call_api(**http_info)

    def list_ops_session_invoker(self, request):
        http_info = self._list_ops_session_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _list_ops_session_http_info(cls, request):
        http_info = {
            "method": "POST",
            "resource_path": "/v1/ops/observation/sessions",
            "request_type": request.__class__.__name__,
            "response_type": "ListOpsSessionResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if 'body' in local_var_params:
            body = local_var_params['body']
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def show_ops_session(self, request):
        r"""查询会话详情

        查询会话详情
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for ShowOpsSession
        :type request: :class:`huaweicloudsdkagentarts.v1.ShowOpsSessionRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.ShowOpsSessionResponse`
        """
        http_info = self._show_ops_session_http_info(request)
        return self._call_api(**http_info)

    def show_ops_session_invoker(self, request):
        http_info = self._show_ops_session_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _show_ops_session_http_info(cls, request):
        http_info = {
            "method": "GET",
            "resource_path": "/v1/ops/observation/sessions/{session_id}",
            "request_type": request.__class__.__name__,
            "response_type": "ShowOpsSessionResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'session_id' in local_var_params:
            path_params['session_id'] = local_var_params['session_id']

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def show_ops_subscription_aom_info(self, request):
        r"""查询租户关联的AOM信息

        查询租户关联的AOM信息
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for ShowOpsSubscriptionAomInfo
        :type request: :class:`huaweicloudsdkagentarts.v1.ShowOpsSubscriptionAomInfoRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.ShowOpsSubscriptionAomInfoResponse`
        """
        http_info = self._show_ops_subscription_aom_info_http_info(request)
        return self._call_api(**http_info)

    def show_ops_subscription_aom_info_invoker(self, request):
        http_info = self._show_ops_subscription_aom_info_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _show_ops_subscription_aom_info_http_info(cls, request):
        http_info = {
            "method": "GET",
            "resource_path": "/v1/ops/observation/subscription/aom",
            "request_type": request.__class__.__name__,
            "response_type": "ShowOpsSubscriptionAomInfoResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def show_ops_subscription_apm_info(self, request):
        r"""查询租户关联的APM信息

        查询租户关联的APM信息
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for ShowOpsSubscriptionApmInfo
        :type request: :class:`huaweicloudsdkagentarts.v1.ShowOpsSubscriptionApmInfoRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.ShowOpsSubscriptionApmInfoResponse`
        """
        http_info = self._show_ops_subscription_apm_info_http_info(request)
        return self._call_api(**http_info)

    def show_ops_subscription_apm_info_invoker(self, request):
        http_info = self._show_ops_subscription_apm_info_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _show_ops_subscription_apm_info_http_info(cls, request):
        http_info = {
            "method": "GET",
            "resource_path": "/v1/ops/observation/subscription/apm",
            "request_type": request.__class__.__name__,
            "response_type": "ShowOpsSubscriptionApmInfoResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def show_ops_subscription_info(self, request):
        r"""查询租户关联的AOM /APM /LTS信息

        查询租户关联的AOM /APM /LTS信息
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for ShowOpsSubscriptionInfo
        :type request: :class:`huaweicloudsdkagentarts.v1.ShowOpsSubscriptionInfoRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.ShowOpsSubscriptionInfoResponse`
        """
        http_info = self._show_ops_subscription_info_http_info(request)
        return self._call_api(**http_info)

    def show_ops_subscription_info_invoker(self, request):
        http_info = self._show_ops_subscription_info_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _show_ops_subscription_info_http_info(cls, request):
        http_info = {
            "method": "GET",
            "resource_path": "/v1/ops/observation/subscription",
            "request_type": request.__class__.__name__,
            "response_type": "ShowOpsSubscriptionInfoResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def show_ops_subscription_lts_info(self, request):
        r"""查询租户关联的LTS信息

        查询租户关联的日志组日志流信息
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for ShowOpsSubscriptionLtsInfo
        :type request: :class:`huaweicloudsdkagentarts.v1.ShowOpsSubscriptionLtsInfoRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.ShowOpsSubscriptionLtsInfoResponse`
        """
        http_info = self._show_ops_subscription_lts_info_http_info(request)
        return self._call_api(**http_info)

    def show_ops_subscription_lts_info_invoker(self, request):
        http_info = self._show_ops_subscription_lts_info_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _show_ops_subscription_lts_info_http_info(cls, request):
        http_info = {
            "method": "GET",
            "resource_path": "/v1/ops/observation/agents/{agent_id}/subscription/lts",
            "request_type": request.__class__.__name__,
            "response_type": "ShowOpsSubscriptionLtsInfoResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'agent_id' in local_var_params:
            path_params['agent_id'] = local_var_params['agent_id']

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def list_ops_trace(self, request):
        r"""查询trace列表

        查询trace列表
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for ListOpsTrace
        :type request: :class:`huaweicloudsdkagentarts.v1.ListOpsTraceRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.ListOpsTraceResponse`
        """
        http_info = self._list_ops_trace_http_info(request)
        return self._call_api(**http_info)

    def list_ops_trace_invoker(self, request):
        http_info = self._list_ops_trace_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _list_ops_trace_http_info(cls, request):
        http_info = {
            "method": "POST",
            "resource_path": "/v1/ops/observation/traces",
            "request_type": request.__class__.__name__,
            "response_type": "ListOpsTraceResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if 'body' in local_var_params:
            body = local_var_params['body']
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def show_ops_trace(self, request):
        r"""查询调用链详细信息

        查询调用链详细信息
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for ShowOpsTrace
        :type request: :class:`huaweicloudsdkagentarts.v1.ShowOpsTraceRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.ShowOpsTraceResponse`
        """
        http_info = self._show_ops_trace_http_info(request)
        return self._call_api(**http_info)

    def show_ops_trace_invoker(self, request):
        http_info = self._show_ops_trace_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _show_ops_trace_http_info(cls, request):
        http_info = {
            "method": "GET",
            "resource_path": "/v1/ops/observation/traces/{trace_id}",
            "request_type": request.__class__.__name__,
            "response_type": "ShowOpsTraceResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'trace_id' in local_var_params:
            path_params['trace_id'] = local_var_params['trace_id']

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def tag_ops_trace_label(self, request):
        r"""Trace数据标注

        trace数据打标签
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for TagOpsTraceLabel
        :type request: :class:`huaweicloudsdkagentarts.v1.TagOpsTraceLabelRequest`
        :rtype: :class:`huaweicloudsdkagentarts.v1.TagOpsTraceLabelResponse`
        """
        http_info = self._tag_ops_trace_label_http_info(request)
        return self._call_api(**http_info)

    def tag_ops_trace_label_invoker(self, request):
        http_info = self._tag_ops_trace_label_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _tag_ops_trace_label_http_info(cls, request):
        http_info = {
            "method": "POST",
            "resource_path": "/v1/ops/observation/traces/{trace_id}/label",
            "request_type": request.__class__.__name__,
            "response_type": "TagOpsTraceLabelResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'trace_id' in local_var_params:
            path_params['trace_id'] = local_var_params['trace_id']

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if 'body' in local_var_params:
            body = local_var_params['body']
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['BearerAuth', 'IAMToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def _call_api(self, **kwargs):
        try:
            return self.do_http_request(**kwargs)
        except TypeError:
            import inspect
            params = inspect.signature(self.do_http_request).parameters
            http_info = {param_name: kwargs.get(param_name) for param_name in params if param_name in kwargs}
            return self.do_http_request(**http_info)

    def call_api(self, resource_path, method, path_params=None, query_params=None, header_params=None, body=None,
                 post_params=None, cname=None, response_type=None, response_headers=None, auth_settings=None,
                 collection_formats=None, request_type=None):
        """Makes the HTTP request and returns deserialized data.

        :param resource_path: Path to method endpoint.
        :param method: Method to call.
        :param path_params: Path parameters in the url.
        :param query_params: Query parameters in the url.
        :param header_params: Header parameters to be placed in the request header.
        :param body: Request body.
        :param post_params: Request post form parameters,
            for `application/x-www-form-urlencoded`, `multipart/form-data`.
        :param cname: Used for obs endpoint.
        :param auth_settings: Auth Settings names for the request.
        :param response_type: Response data type.
        :param response_headers: Header should be added to response data.
        :param collection_formats: dict of collection formats for path, query,
            header, and post parameters.
        :param request_type: Request data type.
        :return:
            Return the response directly.
        """
        return self.do_http_request(
            method=method,
            resource_path=resource_path,
            path_params=path_params,
            query_params=query_params,
            header_params=header_params,
            body=body,
            post_params=post_params,
            cname=cname,
            response_type=response_type,
            response_headers=response_headers,
            collection_formats=collection_formats,
            request_type=request_type)
