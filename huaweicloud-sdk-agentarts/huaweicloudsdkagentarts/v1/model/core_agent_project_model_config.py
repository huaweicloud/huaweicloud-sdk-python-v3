# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class CoreAgentProjectModelConfig:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'provider_id': 'str',
        'provider_name': 'str',
        'model_id': 'str',
        'model_name': 'str',
        'gateway_id': 'str',
        'gateway_name': 'str'
    }

    attribute_map = {
        'provider_id': 'provider_id',
        'provider_name': 'provider_name',
        'model_id': 'model_id',
        'model_name': 'model_name',
        'gateway_id': 'gateway_id',
        'gateway_name': 'gateway_name'
    }

    def __init__(self, provider_id=None, provider_name=None, model_id=None, model_name=None, gateway_id=None, gateway_name=None):
        r"""CoreAgentProjectModelConfig

        The model defined in huaweicloud sdk

        :param provider_id: **参数解释**： 模型供应商ID。 **取值范围**： 不涉及。 
        :type provider_id: str
        :param provider_name: **参数解释**： 模型供应商名称。 **取值范围**： 不涉及。 
        :type provider_name: str
        :param model_id: **参数解释**： 模型ID。 **取值范围**： 不涉及。 
        :type model_id: str
        :param model_name: **参数解释**： 模型名称。 **取值范围**： 不涉及。 
        :type model_name: str
        :param gateway_id: **参数解释**： 模型网关ID。 **取值范围**： 不涉及。 
        :type gateway_id: str
        :param gateway_name: **参数解释**： 模型网关名称。 **取值范围**： 不涉及。 
        :type gateway_name: str
        """
        
        

        self._provider_id = None
        self._provider_name = None
        self._model_id = None
        self._model_name = None
        self._gateway_id = None
        self._gateway_name = None
        self.discriminator = None

        if provider_id is not None:
            self.provider_id = provider_id
        if provider_name is not None:
            self.provider_name = provider_name
        if model_id is not None:
            self.model_id = model_id
        if model_name is not None:
            self.model_name = model_name
        if gateway_id is not None:
            self.gateway_id = gateway_id
        if gateway_name is not None:
            self.gateway_name = gateway_name

    @property
    def provider_id(self):
        r"""Gets the provider_id of this CoreAgentProjectModelConfig.

        **参数解释**： 模型供应商ID。 **取值范围**： 不涉及。 

        :return: The provider_id of this CoreAgentProjectModelConfig.
        :rtype: str
        """
        return self._provider_id

    @provider_id.setter
    def provider_id(self, provider_id):
        r"""Sets the provider_id of this CoreAgentProjectModelConfig.

        **参数解释**： 模型供应商ID。 **取值范围**： 不涉及。 

        :param provider_id: The provider_id of this CoreAgentProjectModelConfig.
        :type provider_id: str
        """
        self._provider_id = provider_id

    @property
    def provider_name(self):
        r"""Gets the provider_name of this CoreAgentProjectModelConfig.

        **参数解释**： 模型供应商名称。 **取值范围**： 不涉及。 

        :return: The provider_name of this CoreAgentProjectModelConfig.
        :rtype: str
        """
        return self._provider_name

    @provider_name.setter
    def provider_name(self, provider_name):
        r"""Sets the provider_name of this CoreAgentProjectModelConfig.

        **参数解释**： 模型供应商名称。 **取值范围**： 不涉及。 

        :param provider_name: The provider_name of this CoreAgentProjectModelConfig.
        :type provider_name: str
        """
        self._provider_name = provider_name

    @property
    def model_id(self):
        r"""Gets the model_id of this CoreAgentProjectModelConfig.

        **参数解释**： 模型ID。 **取值范围**： 不涉及。 

        :return: The model_id of this CoreAgentProjectModelConfig.
        :rtype: str
        """
        return self._model_id

    @model_id.setter
    def model_id(self, model_id):
        r"""Sets the model_id of this CoreAgentProjectModelConfig.

        **参数解释**： 模型ID。 **取值范围**： 不涉及。 

        :param model_id: The model_id of this CoreAgentProjectModelConfig.
        :type model_id: str
        """
        self._model_id = model_id

    @property
    def model_name(self):
        r"""Gets the model_name of this CoreAgentProjectModelConfig.

        **参数解释**： 模型名称。 **取值范围**： 不涉及。 

        :return: The model_name of this CoreAgentProjectModelConfig.
        :rtype: str
        """
        return self._model_name

    @model_name.setter
    def model_name(self, model_name):
        r"""Sets the model_name of this CoreAgentProjectModelConfig.

        **参数解释**： 模型名称。 **取值范围**： 不涉及。 

        :param model_name: The model_name of this CoreAgentProjectModelConfig.
        :type model_name: str
        """
        self._model_name = model_name

    @property
    def gateway_id(self):
        r"""Gets the gateway_id of this CoreAgentProjectModelConfig.

        **参数解释**： 模型网关ID。 **取值范围**： 不涉及。 

        :return: The gateway_id of this CoreAgentProjectModelConfig.
        :rtype: str
        """
        return self._gateway_id

    @gateway_id.setter
    def gateway_id(self, gateway_id):
        r"""Sets the gateway_id of this CoreAgentProjectModelConfig.

        **参数解释**： 模型网关ID。 **取值范围**： 不涉及。 

        :param gateway_id: The gateway_id of this CoreAgentProjectModelConfig.
        :type gateway_id: str
        """
        self._gateway_id = gateway_id

    @property
    def gateway_name(self):
        r"""Gets the gateway_name of this CoreAgentProjectModelConfig.

        **参数解释**： 模型网关名称。 **取值范围**： 不涉及。 

        :return: The gateway_name of this CoreAgentProjectModelConfig.
        :rtype: str
        """
        return self._gateway_name

    @gateway_name.setter
    def gateway_name(self, gateway_name):
        r"""Sets the gateway_name of this CoreAgentProjectModelConfig.

        **参数解释**： 模型网关名称。 **取值范围**： 不涉及。 

        :param gateway_name: The gateway_name of this CoreAgentProjectModelConfig.
        :type gateway_name: str
        """
        self._gateway_name = gateway_name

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
        if not isinstance(other, CoreAgentProjectModelConfig):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
