# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class CoreGatewayPolicyEngineConfiguration:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'policy_engine_id': 'str',
        'policy_engine_name': 'str',
        'mode': 'str'
    }

    attribute_map = {
        'policy_engine_id': 'policy_engine_id',
        'policy_engine_name': 'policy_engine_name',
        'mode': 'mode'
    }

    def __init__(self, policy_engine_id=None, policy_engine_name=None, mode=None):
        r"""CoreGatewayPolicyEngineConfiguration

        The model defined in huaweicloud sdk

        :param policy_engine_id: **参数解释：** 策略引擎ID。 **取值范围：** 匹配标准的UUID格式（8-4-4-4-12的十六进制数字串，由连字符分隔），符合正则条件^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$。 
        :type policy_engine_id: str
        :param policy_engine_name: **参数解释：** 策略引擎名称。 **取值范围：** 长度为 1-128 个字符。 
        :type policy_engine_name: str
        :param mode: **参数解释：** 策略引擎运行模式。 **取值范围：** - &#x60;LOG_ONLY&#x60;: 仅记录日志，不执行策略拦截。 - &#x60;ENFORCE&#x60;: 强制执行策略拦截。 
        :type mode: str
        """
        
        

        self._policy_engine_id = None
        self._policy_engine_name = None
        self._mode = None
        self.discriminator = None

        self.policy_engine_id = policy_engine_id
        self.policy_engine_name = policy_engine_name
        self.mode = mode

    @property
    def policy_engine_id(self):
        r"""Gets the policy_engine_id of this CoreGatewayPolicyEngineConfiguration.

        **参数解释：** 策略引擎ID。 **取值范围：** 匹配标准的UUID格式（8-4-4-4-12的十六进制数字串，由连字符分隔），符合正则条件^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$。 

        :return: The policy_engine_id of this CoreGatewayPolicyEngineConfiguration.
        :rtype: str
        """
        return self._policy_engine_id

    @policy_engine_id.setter
    def policy_engine_id(self, policy_engine_id):
        r"""Sets the policy_engine_id of this CoreGatewayPolicyEngineConfiguration.

        **参数解释：** 策略引擎ID。 **取值范围：** 匹配标准的UUID格式（8-4-4-4-12的十六进制数字串，由连字符分隔），符合正则条件^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$。 

        :param policy_engine_id: The policy_engine_id of this CoreGatewayPolicyEngineConfiguration.
        :type policy_engine_id: str
        """
        self._policy_engine_id = policy_engine_id

    @property
    def policy_engine_name(self):
        r"""Gets the policy_engine_name of this CoreGatewayPolicyEngineConfiguration.

        **参数解释：** 策略引擎名称。 **取值范围：** 长度为 1-128 个字符。 

        :return: The policy_engine_name of this CoreGatewayPolicyEngineConfiguration.
        :rtype: str
        """
        return self._policy_engine_name

    @policy_engine_name.setter
    def policy_engine_name(self, policy_engine_name):
        r"""Sets the policy_engine_name of this CoreGatewayPolicyEngineConfiguration.

        **参数解释：** 策略引擎名称。 **取值范围：** 长度为 1-128 个字符。 

        :param policy_engine_name: The policy_engine_name of this CoreGatewayPolicyEngineConfiguration.
        :type policy_engine_name: str
        """
        self._policy_engine_name = policy_engine_name

    @property
    def mode(self):
        r"""Gets the mode of this CoreGatewayPolicyEngineConfiguration.

        **参数解释：** 策略引擎运行模式。 **取值范围：** - `LOG_ONLY`: 仅记录日志，不执行策略拦截。 - `ENFORCE`: 强制执行策略拦截。 

        :return: The mode of this CoreGatewayPolicyEngineConfiguration.
        :rtype: str
        """
        return self._mode

    @mode.setter
    def mode(self, mode):
        r"""Sets the mode of this CoreGatewayPolicyEngineConfiguration.

        **参数解释：** 策略引擎运行模式。 **取值范围：** - `LOG_ONLY`: 仅记录日志，不执行策略拦截。 - `ENFORCE`: 强制执行策略拦截。 

        :param mode: The mode of this CoreGatewayPolicyEngineConfiguration.
        :type mode: str
        """
        self._mode = mode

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
        if not isinstance(other, CoreGatewayPolicyEngineConfiguration):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
