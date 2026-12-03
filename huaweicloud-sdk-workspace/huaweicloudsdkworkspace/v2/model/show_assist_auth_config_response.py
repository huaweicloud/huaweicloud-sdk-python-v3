# coding: utf-8

from huaweicloudsdkcore.sdk_response import SdkResponse
from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class ShowAssistAuthConfigResponse(SdkResponse):

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'otp_config_info': 'OtpConfigInfo',
        'main_auth_config_id': 'str',
        'config_id': 'str',
        'name': 'str',
        'priority': 'int',
        'auth_type': 'str',
        'access_mode': 'str',
        'description': 'str',
        'enabled': 'bool'
    }

    attribute_map = {
        'otp_config_info': 'otp_config_info',
        'main_auth_config_id': 'main_auth_config_id',
        'config_id': 'config_id',
        'name': 'name',
        'priority': 'priority',
        'auth_type': 'auth_type',
        'access_mode': 'access_mode',
        'description': 'description',
        'enabled': 'enabled'
    }

    def __init__(self, otp_config_info=None, main_auth_config_id=None, config_id=None, name=None, priority=None, auth_type=None, access_mode=None, description=None, enabled=None):
        r"""ShowAssistAuthConfigResponse

        The model defined in huaweicloud sdk

        :param otp_config_info: 
        :type otp_config_info: :class:`huaweicloudsdkworkspace.v2.OtpConfigInfo`
        :param main_auth_config_id: 主认证配置id
        :type main_auth_config_id: str
        :param config_id: 策略ID
        :type config_id: str
        :param name: 策略名称
        :type name: str
        :param priority: 优先级
        :type priority: int
        :param auth_type: 认证类型。 - NONE：无辅助认证 - OTP：OTP辅助认证 - RADIUS_GATEWAY：一步法RADIUS辅助认证 - RADIUS：RADIUS辅助认证 - SMS_MFA：短信MFA辅助认证
        :type auth_type: str
        :param access_mode: 接入模式 - INTERNET：互联网接入 - DEDICATED：专线接入 - BOTH: 全部
        :type access_mode: str
        :param description: 策略描述
        :type description: str
        :param enabled: 是否启用
        :type enabled: bool
        """
        
        super().__init__()

        self._otp_config_info = None
        self._main_auth_config_id = None
        self._config_id = None
        self._name = None
        self._priority = None
        self._auth_type = None
        self._access_mode = None
        self._description = None
        self._enabled = None
        self.discriminator = None

        if otp_config_info is not None:
            self.otp_config_info = otp_config_info
        if main_auth_config_id is not None:
            self.main_auth_config_id = main_auth_config_id
        if config_id is not None:
            self.config_id = config_id
        if name is not None:
            self.name = name
        if priority is not None:
            self.priority = priority
        if auth_type is not None:
            self.auth_type = auth_type
        if access_mode is not None:
            self.access_mode = access_mode
        if description is not None:
            self.description = description
        if enabled is not None:
            self.enabled = enabled

    @property
    def otp_config_info(self):
        r"""Gets the otp_config_info of this ShowAssistAuthConfigResponse.

        :return: The otp_config_info of this ShowAssistAuthConfigResponse.
        :rtype: :class:`huaweicloudsdkworkspace.v2.OtpConfigInfo`
        """
        return self._otp_config_info

    @otp_config_info.setter
    def otp_config_info(self, otp_config_info):
        r"""Sets the otp_config_info of this ShowAssistAuthConfigResponse.

        :param otp_config_info: The otp_config_info of this ShowAssistAuthConfigResponse.
        :type otp_config_info: :class:`huaweicloudsdkworkspace.v2.OtpConfigInfo`
        """
        self._otp_config_info = otp_config_info

    @property
    def main_auth_config_id(self):
        r"""Gets the main_auth_config_id of this ShowAssistAuthConfigResponse.

        主认证配置id

        :return: The main_auth_config_id of this ShowAssistAuthConfigResponse.
        :rtype: str
        """
        return self._main_auth_config_id

    @main_auth_config_id.setter
    def main_auth_config_id(self, main_auth_config_id):
        r"""Sets the main_auth_config_id of this ShowAssistAuthConfigResponse.

        主认证配置id

        :param main_auth_config_id: The main_auth_config_id of this ShowAssistAuthConfigResponse.
        :type main_auth_config_id: str
        """
        self._main_auth_config_id = main_auth_config_id

    @property
    def config_id(self):
        r"""Gets the config_id of this ShowAssistAuthConfigResponse.

        策略ID

        :return: The config_id of this ShowAssistAuthConfigResponse.
        :rtype: str
        """
        return self._config_id

    @config_id.setter
    def config_id(self, config_id):
        r"""Sets the config_id of this ShowAssistAuthConfigResponse.

        策略ID

        :param config_id: The config_id of this ShowAssistAuthConfigResponse.
        :type config_id: str
        """
        self._config_id = config_id

    @property
    def name(self):
        r"""Gets the name of this ShowAssistAuthConfigResponse.

        策略名称

        :return: The name of this ShowAssistAuthConfigResponse.
        :rtype: str
        """
        return self._name

    @name.setter
    def name(self, name):
        r"""Sets the name of this ShowAssistAuthConfigResponse.

        策略名称

        :param name: The name of this ShowAssistAuthConfigResponse.
        :type name: str
        """
        self._name = name

    @property
    def priority(self):
        r"""Gets the priority of this ShowAssistAuthConfigResponse.

        优先级

        :return: The priority of this ShowAssistAuthConfigResponse.
        :rtype: int
        """
        return self._priority

    @priority.setter
    def priority(self, priority):
        r"""Sets the priority of this ShowAssistAuthConfigResponse.

        优先级

        :param priority: The priority of this ShowAssistAuthConfigResponse.
        :type priority: int
        """
        self._priority = priority

    @property
    def auth_type(self):
        r"""Gets the auth_type of this ShowAssistAuthConfigResponse.

        认证类型。 - NONE：无辅助认证 - OTP：OTP辅助认证 - RADIUS_GATEWAY：一步法RADIUS辅助认证 - RADIUS：RADIUS辅助认证 - SMS_MFA：短信MFA辅助认证

        :return: The auth_type of this ShowAssistAuthConfigResponse.
        :rtype: str
        """
        return self._auth_type

    @auth_type.setter
    def auth_type(self, auth_type):
        r"""Sets the auth_type of this ShowAssistAuthConfigResponse.

        认证类型。 - NONE：无辅助认证 - OTP：OTP辅助认证 - RADIUS_GATEWAY：一步法RADIUS辅助认证 - RADIUS：RADIUS辅助认证 - SMS_MFA：短信MFA辅助认证

        :param auth_type: The auth_type of this ShowAssistAuthConfigResponse.
        :type auth_type: str
        """
        self._auth_type = auth_type

    @property
    def access_mode(self):
        r"""Gets the access_mode of this ShowAssistAuthConfigResponse.

        接入模式 - INTERNET：互联网接入 - DEDICATED：专线接入 - BOTH: 全部

        :return: The access_mode of this ShowAssistAuthConfigResponse.
        :rtype: str
        """
        return self._access_mode

    @access_mode.setter
    def access_mode(self, access_mode):
        r"""Sets the access_mode of this ShowAssistAuthConfigResponse.

        接入模式 - INTERNET：互联网接入 - DEDICATED：专线接入 - BOTH: 全部

        :param access_mode: The access_mode of this ShowAssistAuthConfigResponse.
        :type access_mode: str
        """
        self._access_mode = access_mode

    @property
    def description(self):
        r"""Gets the description of this ShowAssistAuthConfigResponse.

        策略描述

        :return: The description of this ShowAssistAuthConfigResponse.
        :rtype: str
        """
        return self._description

    @description.setter
    def description(self, description):
        r"""Sets the description of this ShowAssistAuthConfigResponse.

        策略描述

        :param description: The description of this ShowAssistAuthConfigResponse.
        :type description: str
        """
        self._description = description

    @property
    def enabled(self):
        r"""Gets the enabled of this ShowAssistAuthConfigResponse.

        是否启用

        :return: The enabled of this ShowAssistAuthConfigResponse.
        :rtype: bool
        """
        return self._enabled

    @enabled.setter
    def enabled(self, enabled):
        r"""Sets the enabled of this ShowAssistAuthConfigResponse.

        是否启用

        :param enabled: The enabled of this ShowAssistAuthConfigResponse.
        :type enabled: bool
        """
        self._enabled = enabled

    def to_dict(self):
        import warnings
        warnings.warn("ShowAssistAuthConfigResponse.to_dict() is deprecated and no longer maintained, "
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
        if not isinstance(other, ShowAssistAuthConfigResponse):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
