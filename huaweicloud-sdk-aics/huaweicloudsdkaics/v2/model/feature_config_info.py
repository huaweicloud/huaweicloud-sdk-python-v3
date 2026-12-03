# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class FeatureConfigInfo:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'id': 'str',
        'service': 'str',
        'domain_id': 'str',
        'feature': 'str',
        'switch': 'bool',
        'type': 'str',
        'value': 'str',
        'description': 'str'
    }

    attribute_map = {
        'id': 'id',
        'service': 'service',
        'domain_id': 'domain_id',
        'feature': 'feature',
        'switch': 'switch',
        'type': 'type',
        'value': 'value',
        'description': 'description'
    }

    def __init__(self, id=None, service=None, domain_id=None, feature=None, switch=None, type=None, value=None, description=None):
        r"""FeatureConfigInfo

        The model defined in huaweicloud sdk

        :param id: **参数解释**: 特性配置ID。 **取值范围**: 不涉及 
        :type id: str
        :param service: **参数解释**: 服务名称。 **取值范围**:  - AICS 
        :type service: str
        :param domain_id: **参数解释**: 租户Domain ID。 **取值范围**: 不涉及 
        :type domain_id: str
        :param feature: **参数解释**: 特性配置名称。 **取值范围**: 不涉及 
        :type feature: str
        :param switch: **参数解释**: 特性配置的开关。 **取值范围**:  - true - false 
        :type switch: bool
        :param type: **参数解释**:  特性配置取值类型。 **取值范围**:    - BOOL  - INT  - LIST  - VARCHAR 
        :type type: str
        :param value: **参数解释**:  特性配置取值。 **取值范围**: 不涉及 
        :type value: str
        :param description: **参数解释**:  特性配置描述。 **取值范围**: 不涉及 
        :type description: str
        """
        
        

        self._id = None
        self._service = None
        self._domain_id = None
        self._feature = None
        self._switch = None
        self._type = None
        self._value = None
        self._description = None
        self.discriminator = None

        if id is not None:
            self.id = id
        if service is not None:
            self.service = service
        if domain_id is not None:
            self.domain_id = domain_id
        if feature is not None:
            self.feature = feature
        if switch is not None:
            self.switch = switch
        if type is not None:
            self.type = type
        if value is not None:
            self.value = value
        if description is not None:
            self.description = description

    @property
    def id(self):
        r"""Gets the id of this FeatureConfigInfo.

        **参数解释**: 特性配置ID。 **取值范围**: 不涉及 

        :return: The id of this FeatureConfigInfo.
        :rtype: str
        """
        return self._id

    @id.setter
    def id(self, id):
        r"""Sets the id of this FeatureConfigInfo.

        **参数解释**: 特性配置ID。 **取值范围**: 不涉及 

        :param id: The id of this FeatureConfigInfo.
        :type id: str
        """
        self._id = id

    @property
    def service(self):
        r"""Gets the service of this FeatureConfigInfo.

        **参数解释**: 服务名称。 **取值范围**:  - AICS 

        :return: The service of this FeatureConfigInfo.
        :rtype: str
        """
        return self._service

    @service.setter
    def service(self, service):
        r"""Sets the service of this FeatureConfigInfo.

        **参数解释**: 服务名称。 **取值范围**:  - AICS 

        :param service: The service of this FeatureConfigInfo.
        :type service: str
        """
        self._service = service

    @property
    def domain_id(self):
        r"""Gets the domain_id of this FeatureConfigInfo.

        **参数解释**: 租户Domain ID。 **取值范围**: 不涉及 

        :return: The domain_id of this FeatureConfigInfo.
        :rtype: str
        """
        return self._domain_id

    @domain_id.setter
    def domain_id(self, domain_id):
        r"""Sets the domain_id of this FeatureConfigInfo.

        **参数解释**: 租户Domain ID。 **取值范围**: 不涉及 

        :param domain_id: The domain_id of this FeatureConfigInfo.
        :type domain_id: str
        """
        self._domain_id = domain_id

    @property
    def feature(self):
        r"""Gets the feature of this FeatureConfigInfo.

        **参数解释**: 特性配置名称。 **取值范围**: 不涉及 

        :return: The feature of this FeatureConfigInfo.
        :rtype: str
        """
        return self._feature

    @feature.setter
    def feature(self, feature):
        r"""Sets the feature of this FeatureConfigInfo.

        **参数解释**: 特性配置名称。 **取值范围**: 不涉及 

        :param feature: The feature of this FeatureConfigInfo.
        :type feature: str
        """
        self._feature = feature

    @property
    def switch(self):
        r"""Gets the switch of this FeatureConfigInfo.

        **参数解释**: 特性配置的开关。 **取值范围**:  - true - false 

        :return: The switch of this FeatureConfigInfo.
        :rtype: bool
        """
        return self._switch

    @switch.setter
    def switch(self, switch):
        r"""Sets the switch of this FeatureConfigInfo.

        **参数解释**: 特性配置的开关。 **取值范围**:  - true - false 

        :param switch: The switch of this FeatureConfigInfo.
        :type switch: bool
        """
        self._switch = switch

    @property
    def type(self):
        r"""Gets the type of this FeatureConfigInfo.

        **参数解释**:  特性配置取值类型。 **取值范围**:    - BOOL  - INT  - LIST  - VARCHAR 

        :return: The type of this FeatureConfigInfo.
        :rtype: str
        """
        return self._type

    @type.setter
    def type(self, type):
        r"""Sets the type of this FeatureConfigInfo.

        **参数解释**:  特性配置取值类型。 **取值范围**:    - BOOL  - INT  - LIST  - VARCHAR 

        :param type: The type of this FeatureConfigInfo.
        :type type: str
        """
        self._type = type

    @property
    def value(self):
        r"""Gets the value of this FeatureConfigInfo.

        **参数解释**:  特性配置取值。 **取值范围**: 不涉及 

        :return: The value of this FeatureConfigInfo.
        :rtype: str
        """
        return self._value

    @value.setter
    def value(self, value):
        r"""Sets the value of this FeatureConfigInfo.

        **参数解释**:  特性配置取值。 **取值范围**: 不涉及 

        :param value: The value of this FeatureConfigInfo.
        :type value: str
        """
        self._value = value

    @property
    def description(self):
        r"""Gets the description of this FeatureConfigInfo.

        **参数解释**:  特性配置描述。 **取值范围**: 不涉及 

        :return: The description of this FeatureConfigInfo.
        :rtype: str
        """
        return self._description

    @description.setter
    def description(self, description):
        r"""Sets the description of this FeatureConfigInfo.

        **参数解释**:  特性配置描述。 **取值范围**: 不涉及 

        :param description: The description of this FeatureConfigInfo.
        :type description: str
        """
        self._description = description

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
        if not isinstance(other, FeatureConfigInfo):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
