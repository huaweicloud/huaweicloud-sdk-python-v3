# coding: utf-8

from huaweicloudsdkcore.sdk_response import SdkResponse
from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class CheckStatusResponse(SdkResponse):

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'check_kerberos_password_rsp': 'CheckKerberosPasswordRsp',
        'invalid_code': 'str',
        'invalid_msg': 'str'
    }

    attribute_map = {
        'check_kerberos_password_rsp': 'check_kerberos_password_rsp',
        'invalid_code': 'invalid_code',
        'invalid_msg': 'invalid_msg'
    }

    def __init__(self, check_kerberos_password_rsp=None, invalid_code=None, invalid_msg=None):
        r"""CheckStatusResponse

        The model defined in huaweicloud sdk

        :param check_kerberos_password_rsp: 
        :type check_kerberos_password_rsp: :class:`huaweicloudsdkworkspace.v2.CheckKerberosPasswordRsp`
        :param invalid_code: 出错时错误码。
        :type invalid_code: str
        :param invalid_msg: 出错时错误描述。
        :type invalid_msg: str
        """
        
        super().__init__()

        self._check_kerberos_password_rsp = None
        self._invalid_code = None
        self._invalid_msg = None
        self.discriminator = None

        if check_kerberos_password_rsp is not None:
            self.check_kerberos_password_rsp = check_kerberos_password_rsp
        if invalid_code is not None:
            self.invalid_code = invalid_code
        if invalid_msg is not None:
            self.invalid_msg = invalid_msg

    @property
    def check_kerberos_password_rsp(self):
        r"""Gets the check_kerberos_password_rsp of this CheckStatusResponse.

        :return: The check_kerberos_password_rsp of this CheckStatusResponse.
        :rtype: :class:`huaweicloudsdkworkspace.v2.CheckKerberosPasswordRsp`
        """
        return self._check_kerberos_password_rsp

    @check_kerberos_password_rsp.setter
    def check_kerberos_password_rsp(self, check_kerberos_password_rsp):
        r"""Sets the check_kerberos_password_rsp of this CheckStatusResponse.

        :param check_kerberos_password_rsp: The check_kerberos_password_rsp of this CheckStatusResponse.
        :type check_kerberos_password_rsp: :class:`huaweicloudsdkworkspace.v2.CheckKerberosPasswordRsp`
        """
        self._check_kerberos_password_rsp = check_kerberos_password_rsp

    @property
    def invalid_code(self):
        r"""Gets the invalid_code of this CheckStatusResponse.

        出错时错误码。

        :return: The invalid_code of this CheckStatusResponse.
        :rtype: str
        """
        return self._invalid_code

    @invalid_code.setter
    def invalid_code(self, invalid_code):
        r"""Sets the invalid_code of this CheckStatusResponse.

        出错时错误码。

        :param invalid_code: The invalid_code of this CheckStatusResponse.
        :type invalid_code: str
        """
        self._invalid_code = invalid_code

    @property
    def invalid_msg(self):
        r"""Gets the invalid_msg of this CheckStatusResponse.

        出错时错误描述。

        :return: The invalid_msg of this CheckStatusResponse.
        :rtype: str
        """
        return self._invalid_msg

    @invalid_msg.setter
    def invalid_msg(self, invalid_msg):
        r"""Sets the invalid_msg of this CheckStatusResponse.

        出错时错误描述。

        :param invalid_msg: The invalid_msg of this CheckStatusResponse.
        :type invalid_msg: str
        """
        self._invalid_msg = invalid_msg

    def to_dict(self):
        import warnings
        warnings.warn("CheckStatusResponse.to_dict() is deprecated and no longer maintained, "
                      "use to_json_object() to get the response content.", DeprecationWarning)
        result = {}

        for attr, _ in self.openapi_types.items():
            value = getattr(self, attr)
            if isinstance(value, list):
                result[attr] = list(map(
                    lambda x: x.to_dict() if hasattr(x, "to_dict") else x,
                    value
                ))
            elif hasattr(value, "to_dict"):
                result[attr] = value.to_dict()
            elif isinstance(value, dict):
                result[attr] = dict(map(
                    lambda item: (item[0], item[1].to_dict())
                    if hasattr(item[1], "to_dict") else item,
                    value.items()
                ))
            else:
                if attr in self.sensitive_list:
                    result[attr] = "****"
                else:
                    result[attr] = value

        return result

    def to_str(self):
        """Returns the string representation of the model"""
        import simplejson as json
        return json.dumps(sanitize_for_serialization(self), ensure_ascii=False)

    def __repr__(self):
        """For `print`"""
        return self.to_str()

    def __eq__(self, other):
        """Returns true if both objects are equal"""
        if not isinstance(other, CheckStatusResponse):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
