# coding: utf-8

from huaweicloudsdkcore.sdk_response import SdkResponse
from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class CreateCertificatePrivateKeyEchoResponse(SdkResponse):

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'request_id': 'str',
        'private_key_echo': 'bool'
    }

    attribute_map = {
        'request_id': 'request_id',
        'private_key_echo': 'private_key_echo'
    }

    def __init__(self, request_id=None, private_key_echo=None):
        r"""CreateCertificatePrivateKeyEchoResponse

        The model defined in huaweicloud sdk

        :param request_id: **参数解释**： 请求ID。  **取值范围**： 由数字、小写字母和中划线（-）组成的字符串，自动生成。
        :type request_id: str
        :param private_key_echo: **参数解释**： ELB证书的私钥回显开关。  **取值范围**： - true：开启回显，证书的列表、详情、创建和更新接口响应字段将会显示私钥内容。 - false：关闭回显，证书的所有接口响应不显示私钥内容，使用脱敏内容（*****）代替。
        :type private_key_echo: bool
        """
        
        super().__init__()

        self._request_id = None
        self._private_key_echo = None
        self.discriminator = None

        if request_id is not None:
            self.request_id = request_id
        if private_key_echo is not None:
            self.private_key_echo = private_key_echo

    @property
    def request_id(self):
        r"""Gets the request_id of this CreateCertificatePrivateKeyEchoResponse.

        **参数解释**： 请求ID。  **取值范围**： 由数字、小写字母和中划线（-）组成的字符串，自动生成。

        :return: The request_id of this CreateCertificatePrivateKeyEchoResponse.
        :rtype: str
        """
        return self._request_id

    @request_id.setter
    def request_id(self, request_id):
        r"""Sets the request_id of this CreateCertificatePrivateKeyEchoResponse.

        **参数解释**： 请求ID。  **取值范围**： 由数字、小写字母和中划线（-）组成的字符串，自动生成。

        :param request_id: The request_id of this CreateCertificatePrivateKeyEchoResponse.
        :type request_id: str
        """
        self._request_id = request_id

    @property
    def private_key_echo(self):
        r"""Gets the private_key_echo of this CreateCertificatePrivateKeyEchoResponse.

        **参数解释**： ELB证书的私钥回显开关。  **取值范围**： - true：开启回显，证书的列表、详情、创建和更新接口响应字段将会显示私钥内容。 - false：关闭回显，证书的所有接口响应不显示私钥内容，使用脱敏内容（*****）代替。

        :return: The private_key_echo of this CreateCertificatePrivateKeyEchoResponse.
        :rtype: bool
        """
        return self._private_key_echo

    @private_key_echo.setter
    def private_key_echo(self, private_key_echo):
        r"""Sets the private_key_echo of this CreateCertificatePrivateKeyEchoResponse.

        **参数解释**： ELB证书的私钥回显开关。  **取值范围**： - true：开启回显，证书的列表、详情、创建和更新接口响应字段将会显示私钥内容。 - false：关闭回显，证书的所有接口响应不显示私钥内容，使用脱敏内容（*****）代替。

        :param private_key_echo: The private_key_echo of this CreateCertificatePrivateKeyEchoResponse.
        :type private_key_echo: bool
        """
        self._private_key_echo = private_key_echo

    def to_dict(self):
        import warnings
        warnings.warn("CreateCertificatePrivateKeyEchoResponse.to_dict() is deprecated and no longer maintained, "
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
        if not isinstance(other, CreateCertificatePrivateKeyEchoResponse):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
