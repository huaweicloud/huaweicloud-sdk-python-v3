# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class AssistAuthMethodConfigRequest:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'auth_type': 'AuthAssistEnum',
        'otp_config_info': 'OtpConfigInfo',
        'config_id': 'str',
        'name': 'str',
        'priority': 'int',
        'access_mode': 'str',
        'description': 'str',
        'enabled': 'bool'
    }

    attribute_map = {
        'auth_type': 'auth_type',
        'otp_config_info': 'otp_config_info',
        'config_id': 'config_id',
        'name': 'name',
        'priority': 'priority',
        'access_mode': 'access_mode',
        'description': 'description',
        'enabled': 'enabled'
    }

    def __init__(self, auth_type=None, otp_config_info=None, config_id=None, name=None, priority=None, access_mode=None, description=None, enabled=None):
        r"""AssistAuthMethodConfigRequest

        The model defined in huaweicloud sdk

        :param auth_type: 
        :type auth_type: :class:`huaweicloudsdkworkspace.v2.AuthAssistEnum`
        :param otp_config_info: 
        :type otp_config_info: :class:`huaweicloudsdkworkspace.v2.OtpConfigInfo`
        :param config_id: 策略ID
        :type config_id: str
        :param name: 策略名称，仅支持中英文字符、数字、- 和 _
        :type name: str
        :param priority: 优先级，范围 1-100
        :type priority: int
        :param access_mode: 接入模式 - INTERNET：互联网接入 - DEDICATED：专线接入 - BOTH: 全部
        :type access_mode: str
        :param description: 策略描述
        :type description: str
        :param enabled: 是否启用
        :type enabled: bool
        """
        
        

        self._auth_type = None
        self._otp_config_info = None
        self._config_id = None
        self._name = None
        self._priority = None
        self._access_mode = None
        self._description = None
        self._enabled = None
        self.discriminator = None

        if auth_type is not None:
            self.auth_type = auth_type
        if otp_config_info is not None:
            self.otp_config_info = otp_config_info
        if config_id is not None:
            self.config_id = config_id
        if name is not None:
            self.name = name
        if priority is not None:
            self.priority = priority
        if access_mode is not None:
            self.access_mode = access_mode
        if description is not None:
            self.description = description
        if enabled is not None:
            self.enabled = enabled

    @property
    def auth_type(self):
        r"""Gets the auth_type of this AssistAuthMethodConfigRequest.

        :return: The auth_type of this AssistAuthMethodConfigRequest.
        :rtype: :class:`huaweicloudsdkworkspace.v2.AuthAssistEnum`
        """
        return self._auth_type

    @auth_type.setter
    def auth_type(self, auth_type):
        r"""Sets the auth_type of this AssistAuthMethodConfigRequest.

        :param auth_type: The auth_type of this AssistAuthMethodConfigRequest.
        :type auth_type: :class:`huaweicloudsdkworkspace.v2.AuthAssistEnum`
        """
        self._auth_type = auth_type

    @property
    def otp_config_info(self):
        r"""Gets the otp_config_info of this AssistAuthMethodConfigRequest.

        :return: The otp_config_info of this AssistAuthMethodConfigRequest.
        :rtype: :class:`huaweicloudsdkworkspace.v2.OtpConfigInfo`
        """
        return self._otp_config_info

    @otp_config_info.setter
    def otp_config_info(self, otp_config_info):
        r"""Sets the otp_config_info of this AssistAuthMethodConfigRequest.

        :param otp_config_info: The otp_config_info of this AssistAuthMethodConfigRequest.
        :type otp_config_info: :class:`huaweicloudsdkworkspace.v2.OtpConfigInfo`
        """
        self._otp_config_info = otp_config_info

    @property
    def config_id(self):
        r"""Gets the config_id of this AssistAuthMethodConfigRequest.

        策略ID

        :return: The config_id of this AssistAuthMethodConfigRequest.
        :rtype: str
        """
        return self._config_id

    @config_id.setter
    def config_id(self, config_id):
        r"""Sets the config_id of this AssistAuthMethodConfigRequest.

        策略ID

        :param config_id: The config_id of this AssistAuthMethodConfigRequest.
        :type config_id: str
        """
        self._config_id = config_id

    @property
    def name(self):
        r"""Gets the name of this AssistAuthMethodConfigRequest.

        策略名称，仅支持中英文字符、数字、- 和 _

        :return: The name of this AssistAuthMethodConfigRequest.
        :rtype: str
        """
        return self._name

    @name.setter
    def name(self, name):
        r"""Sets the name of this AssistAuthMethodConfigRequest.

        策略名称，仅支持中英文字符、数字、- 和 _

        :param name: The name of this AssistAuthMethodConfigRequest.
        :type name: str
        """
        self._name = name

    @property
    def priority(self):
        r"""Gets the priority of this AssistAuthMethodConfigRequest.

        优先级，范围 1-100

        :return: The priority of this AssistAuthMethodConfigRequest.
        :rtype: int
        """
        return self._priority

    @priority.setter
    def priority(self, priority):
        r"""Sets the priority of this AssistAuthMethodConfigRequest.

        优先级，范围 1-100

        :param priority: The priority of this AssistAuthMethodConfigRequest.
        :type priority: int
        """
        self._priority = priority

    @property
    def access_mode(self):
        r"""Gets the access_mode of this AssistAuthMethodConfigRequest.

        接入模式 - INTERNET：互联网接入 - DEDICATED：专线接入 - BOTH: 全部

        :return: The access_mode of this AssistAuthMethodConfigRequest.
        :rtype: str
        """
        return self._access_mode

    @access_mode.setter
    def access_mode(self, access_mode):
        r"""Sets the access_mode of this AssistAuthMethodConfigRequest.

        接入模式 - INTERNET：互联网接入 - DEDICATED：专线接入 - BOTH: 全部

        :param access_mode: The access_mode of this AssistAuthMethodConfigRequest.
        :type access_mode: str
        """
        self._access_mode = access_mode

    @property
    def description(self):
        r"""Gets the description of this AssistAuthMethodConfigRequest.

        策略描述

        :return: The description of this AssistAuthMethodConfigRequest.
        :rtype: str
        """
        return self._description

    @description.setter
    def description(self, description):
        r"""Sets the description of this AssistAuthMethodConfigRequest.

        策略描述

        :param description: The description of this AssistAuthMethodConfigRequest.
        :type description: str
        """
        self._description = description

    @property
    def enabled(self):
        r"""Gets the enabled of this AssistAuthMethodConfigRequest.

        是否启用

        :return: The enabled of this AssistAuthMethodConfigRequest.
        :rtype: bool
        """
        return self._enabled

    @enabled.setter
    def enabled(self, enabled):
        r"""Sets the enabled of this AssistAuthMethodConfigRequest.

        是否启用

        :param enabled: The enabled of this AssistAuthMethodConfigRequest.
        :type enabled: bool
        """
        self._enabled = enabled

    def to_dict(self):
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
        if not isinstance(other, AssistAuthMethodConfigRequest):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
