# coding: utf-8

from huaweicloudsdkcore.sdk_response import SdkResponse
from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class ShowResourceGroupResponse(SdkResponse):

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'group_name': 'str',
        'group_id': 'str',
        'type': 'str',
        'resources': 'list[ResourceGroup]',
        'status': 'StatusSchemaResp',
        'create_time': 'int',
        'meta_data': 'MetaData',
        'enterprise_project_id': 'str',
        'relation_ids': 'list[str]',
        'tags': 'list[ResourceGroupTagRelationResp]',
        'providers': 'str',
        'resource_level': 'str',
        'product_names': 'str',
        'product_resources': 'str',
        'comb_relation': 'object',
        'notification_enabled': 'bool',
        'notification_manner': 'str'
    }

    attribute_map = {
        'group_name': 'group_name',
        'group_id': 'group_id',
        'type': 'type',
        'resources': 'resources',
        'status': 'status',
        'create_time': 'create_time',
        'meta_data': 'meta_data',
        'enterprise_project_id': 'enterprise_project_id',
        'relation_ids': 'relation_ids',
        'tags': 'tags',
        'providers': 'providers',
        'resource_level': 'resource_level',
        'product_names': 'product_names',
        'product_resources': 'product_resources',
        'comb_relation': 'comb_relation',
        'notification_enabled': 'notification_enabled',
        'notification_manner': 'notification_manner'
    }

    def __init__(self, group_name=None, group_id=None, type=None, resources=None, status=None, create_time=None, meta_data=None, enterprise_project_id=None, relation_ids=None, tags=None, providers=None, resource_level=None, product_names=None, product_resources=None, comb_relation=None, notification_enabled=None, notification_manner=None):
        r"""ShowResourceGroupResponse

        The model defined in huaweicloud sdk

        :param group_name: **参数解释**： 资源分组的名称。 **取值范围**： 只能为字母、数字、汉字、-或_，长度为1~128个字符。 
        :type group_name: str
        :param group_id: **参数解释**： 资源分组ID 。 **取值范围**： 以rg开头，后跟22位由字母或数字组成的字符串。长度为2~24个字符。 
        :type group_id: str
        :param type: **参数解释**： 资源分组添加资源方式。 **取值范围**： 取值只能为EPS（同步企业项目），TAG（标签动态匹配），不传为手动添加。 
        :type type: str
        :param resources: **参数解释**： 资源分组中的资源列表，包含namespace、dimensions、status等字段。 
        :type resources: list[:class:`huaweicloudsdkces.v1.ResourceGroup`]
        :param status: 
        :type status: :class:`huaweicloudsdkces.v1.StatusSchemaResp`
        :param create_time: **参数解释**： 资源分组的创建时间，UNIX时间戳，单位毫秒；如：1603819753000。  **取值范围**： 在[1,9223372036854775807]区间内。 
        :type create_time: int
        :param meta_data: 
        :type meta_data: :class:`huaweicloudsdkces.v1.MetaData`
        :param enterprise_project_id: **参数解释**： 创建资源分组时关联的企业项目。 **取值范围**： 默认值为0，表示默认企业项目ID（default）；用户自定义时，ID由数字、字母和-组成。 
        :type enterprise_project_id: str
        :param relation_ids: **参数解释**： 该资源分组内包含的资源来源的企业项目ID。 
        :type relation_ids: list[str]
        :param tags: **参数解释**： 标签动态匹配时的关联标签。 
        :type tags: list[:class:`huaweicloudsdkces.v1.ResourceGroupTagRelationResp`]
        :param providers: **参数解释**： 云服务名称。已废弃。 
        :type providers: str
        :param resource_level: **参数解释**： 资源层级。已废弃。 
        :type resource_level: str
        :param product_names: **参数解释**： 资源层级为云产品时的云产品名称。已废弃。 
        :type product_names: str
        :param product_resources: **参数解释**： 选择资源层级为云产品时的资源详情。已废弃。 
        :type product_resources: str
        :param comb_relation: **参数解释**： 组合匹配参数。已废弃。 
        :type comb_relation: object
        :param notification_enabled: **参数解释**： 是否开启告警通知。已废弃。 
        :type notification_enabled: bool
        :param notification_manner: **参数解释**： 通知方式。已废弃。 
        :type notification_manner: str
        """
        
        super().__init__()

        self._group_name = None
        self._group_id = None
        self._type = None
        self._resources = None
        self._status = None
        self._create_time = None
        self._meta_data = None
        self._enterprise_project_id = None
        self._relation_ids = None
        self._tags = None
        self._providers = None
        self._resource_level = None
        self._product_names = None
        self._product_resources = None
        self._comb_relation = None
        self._notification_enabled = None
        self._notification_manner = None
        self.discriminator = None

        if group_name is not None:
            self.group_name = group_name
        if group_id is not None:
            self.group_id = group_id
        if type is not None:
            self.type = type
        if resources is not None:
            self.resources = resources
        if status is not None:
            self.status = status
        if create_time is not None:
            self.create_time = create_time
        if meta_data is not None:
            self.meta_data = meta_data
        if enterprise_project_id is not None:
            self.enterprise_project_id = enterprise_project_id
        if relation_ids is not None:
            self.relation_ids = relation_ids
        if tags is not None:
            self.tags = tags
        if providers is not None:
            self.providers = providers
        if resource_level is not None:
            self.resource_level = resource_level
        if product_names is not None:
            self.product_names = product_names
        if product_resources is not None:
            self.product_resources = product_resources
        if comb_relation is not None:
            self.comb_relation = comb_relation
        if notification_enabled is not None:
            self.notification_enabled = notification_enabled
        if notification_manner is not None:
            self.notification_manner = notification_manner

    @property
    def group_name(self):
        r"""Gets the group_name of this ShowResourceGroupResponse.

        **参数解释**： 资源分组的名称。 **取值范围**： 只能为字母、数字、汉字、-或_，长度为1~128个字符。 

        :return: The group_name of this ShowResourceGroupResponse.
        :rtype: str
        """
        return self._group_name

    @group_name.setter
    def group_name(self, group_name):
        r"""Sets the group_name of this ShowResourceGroupResponse.

        **参数解释**： 资源分组的名称。 **取值范围**： 只能为字母、数字、汉字、-或_，长度为1~128个字符。 

        :param group_name: The group_name of this ShowResourceGroupResponse.
        :type group_name: str
        """
        self._group_name = group_name

    @property
    def group_id(self):
        r"""Gets the group_id of this ShowResourceGroupResponse.

        **参数解释**： 资源分组ID 。 **取值范围**： 以rg开头，后跟22位由字母或数字组成的字符串。长度为2~24个字符。 

        :return: The group_id of this ShowResourceGroupResponse.
        :rtype: str
        """
        return self._group_id

    @group_id.setter
    def group_id(self, group_id):
        r"""Sets the group_id of this ShowResourceGroupResponse.

        **参数解释**： 资源分组ID 。 **取值范围**： 以rg开头，后跟22位由字母或数字组成的字符串。长度为2~24个字符。 

        :param group_id: The group_id of this ShowResourceGroupResponse.
        :type group_id: str
        """
        self._group_id = group_id

    @property
    def type(self):
        r"""Gets the type of this ShowResourceGroupResponse.

        **参数解释**： 资源分组添加资源方式。 **取值范围**： 取值只能为EPS（同步企业项目），TAG（标签动态匹配），不传为手动添加。 

        :return: The type of this ShowResourceGroupResponse.
        :rtype: str
        """
        return self._type

    @type.setter
    def type(self, type):
        r"""Sets the type of this ShowResourceGroupResponse.

        **参数解释**： 资源分组添加资源方式。 **取值范围**： 取值只能为EPS（同步企业项目），TAG（标签动态匹配），不传为手动添加。 

        :param type: The type of this ShowResourceGroupResponse.
        :type type: str
        """
        self._type = type

    @property
    def resources(self):
        r"""Gets the resources of this ShowResourceGroupResponse.

        **参数解释**： 资源分组中的资源列表，包含namespace、dimensions、status等字段。 

        :return: The resources of this ShowResourceGroupResponse.
        :rtype: list[:class:`huaweicloudsdkces.v1.ResourceGroup`]
        """
        return self._resources

    @resources.setter
    def resources(self, resources):
        r"""Sets the resources of this ShowResourceGroupResponse.

        **参数解释**： 资源分组中的资源列表，包含namespace、dimensions、status等字段。 

        :param resources: The resources of this ShowResourceGroupResponse.
        :type resources: list[:class:`huaweicloudsdkces.v1.ResourceGroup`]
        """
        self._resources = resources

    @property
    def status(self):
        r"""Gets the status of this ShowResourceGroupResponse.

        :return: The status of this ShowResourceGroupResponse.
        :rtype: :class:`huaweicloudsdkces.v1.StatusSchemaResp`
        """
        return self._status

    @status.setter
    def status(self, status):
        r"""Sets the status of this ShowResourceGroupResponse.

        :param status: The status of this ShowResourceGroupResponse.
        :type status: :class:`huaweicloudsdkces.v1.StatusSchemaResp`
        """
        self._status = status

    @property
    def create_time(self):
        r"""Gets the create_time of this ShowResourceGroupResponse.

        **参数解释**： 资源分组的创建时间，UNIX时间戳，单位毫秒；如：1603819753000。  **取值范围**： 在[1,9223372036854775807]区间内。 

        :return: The create_time of this ShowResourceGroupResponse.
        :rtype: int
        """
        return self._create_time

    @create_time.setter
    def create_time(self, create_time):
        r"""Sets the create_time of this ShowResourceGroupResponse.

        **参数解释**： 资源分组的创建时间，UNIX时间戳，单位毫秒；如：1603819753000。  **取值范围**： 在[1,9223372036854775807]区间内。 

        :param create_time: The create_time of this ShowResourceGroupResponse.
        :type create_time: int
        """
        self._create_time = create_time

    @property
    def meta_data(self):
        r"""Gets the meta_data of this ShowResourceGroupResponse.

        :return: The meta_data of this ShowResourceGroupResponse.
        :rtype: :class:`huaweicloudsdkces.v1.MetaData`
        """
        return self._meta_data

    @meta_data.setter
    def meta_data(self, meta_data):
        r"""Sets the meta_data of this ShowResourceGroupResponse.

        :param meta_data: The meta_data of this ShowResourceGroupResponse.
        :type meta_data: :class:`huaweicloudsdkces.v1.MetaData`
        """
        self._meta_data = meta_data

    @property
    def enterprise_project_id(self):
        r"""Gets the enterprise_project_id of this ShowResourceGroupResponse.

        **参数解释**： 创建资源分组时关联的企业项目。 **取值范围**： 默认值为0，表示默认企业项目ID（default）；用户自定义时，ID由数字、字母和-组成。 

        :return: The enterprise_project_id of this ShowResourceGroupResponse.
        :rtype: str
        """
        return self._enterprise_project_id

    @enterprise_project_id.setter
    def enterprise_project_id(self, enterprise_project_id):
        r"""Sets the enterprise_project_id of this ShowResourceGroupResponse.

        **参数解释**： 创建资源分组时关联的企业项目。 **取值范围**： 默认值为0，表示默认企业项目ID（default）；用户自定义时，ID由数字、字母和-组成。 

        :param enterprise_project_id: The enterprise_project_id of this ShowResourceGroupResponse.
        :type enterprise_project_id: str
        """
        self._enterprise_project_id = enterprise_project_id

    @property
    def relation_ids(self):
        r"""Gets the relation_ids of this ShowResourceGroupResponse.

        **参数解释**： 该资源分组内包含的资源来源的企业项目ID。 

        :return: The relation_ids of this ShowResourceGroupResponse.
        :rtype: list[str]
        """
        return self._relation_ids

    @relation_ids.setter
    def relation_ids(self, relation_ids):
        r"""Sets the relation_ids of this ShowResourceGroupResponse.

        **参数解释**： 该资源分组内包含的资源来源的企业项目ID。 

        :param relation_ids: The relation_ids of this ShowResourceGroupResponse.
        :type relation_ids: list[str]
        """
        self._relation_ids = relation_ids

    @property
    def tags(self):
        r"""Gets the tags of this ShowResourceGroupResponse.

        **参数解释**： 标签动态匹配时的关联标签。 

        :return: The tags of this ShowResourceGroupResponse.
        :rtype: list[:class:`huaweicloudsdkces.v1.ResourceGroupTagRelationResp`]
        """
        return self._tags

    @tags.setter
    def tags(self, tags):
        r"""Sets the tags of this ShowResourceGroupResponse.

        **参数解释**： 标签动态匹配时的关联标签。 

        :param tags: The tags of this ShowResourceGroupResponse.
        :type tags: list[:class:`huaweicloudsdkces.v1.ResourceGroupTagRelationResp`]
        """
        self._tags = tags

    @property
    def providers(self):
        r"""Gets the providers of this ShowResourceGroupResponse.

        **参数解释**： 云服务名称。已废弃。 

        :return: The providers of this ShowResourceGroupResponse.
        :rtype: str
        """
        return self._providers

    @providers.setter
    def providers(self, providers):
        r"""Sets the providers of this ShowResourceGroupResponse.

        **参数解释**： 云服务名称。已废弃。 

        :param providers: The providers of this ShowResourceGroupResponse.
        :type providers: str
        """
        self._providers = providers

    @property
    def resource_level(self):
        r"""Gets the resource_level of this ShowResourceGroupResponse.

        **参数解释**： 资源层级。已废弃。 

        :return: The resource_level of this ShowResourceGroupResponse.
        :rtype: str
        """
        return self._resource_level

    @resource_level.setter
    def resource_level(self, resource_level):
        r"""Sets the resource_level of this ShowResourceGroupResponse.

        **参数解释**： 资源层级。已废弃。 

        :param resource_level: The resource_level of this ShowResourceGroupResponse.
        :type resource_level: str
        """
        self._resource_level = resource_level

    @property
    def product_names(self):
        r"""Gets the product_names of this ShowResourceGroupResponse.

        **参数解释**： 资源层级为云产品时的云产品名称。已废弃。 

        :return: The product_names of this ShowResourceGroupResponse.
        :rtype: str
        """
        return self._product_names

    @product_names.setter
    def product_names(self, product_names):
        r"""Sets the product_names of this ShowResourceGroupResponse.

        **参数解释**： 资源层级为云产品时的云产品名称。已废弃。 

        :param product_names: The product_names of this ShowResourceGroupResponse.
        :type product_names: str
        """
        self._product_names = product_names

    @property
    def product_resources(self):
        r"""Gets the product_resources of this ShowResourceGroupResponse.

        **参数解释**： 选择资源层级为云产品时的资源详情。已废弃。 

        :return: The product_resources of this ShowResourceGroupResponse.
        :rtype: str
        """
        return self._product_resources

    @product_resources.setter
    def product_resources(self, product_resources):
        r"""Sets the product_resources of this ShowResourceGroupResponse.

        **参数解释**： 选择资源层级为云产品时的资源详情。已废弃。 

        :param product_resources: The product_resources of this ShowResourceGroupResponse.
        :type product_resources: str
        """
        self._product_resources = product_resources

    @property
    def comb_relation(self):
        r"""Gets the comb_relation of this ShowResourceGroupResponse.

        **参数解释**： 组合匹配参数。已废弃。 

        :return: The comb_relation of this ShowResourceGroupResponse.
        :rtype: object
        """
        return self._comb_relation

    @comb_relation.setter
    def comb_relation(self, comb_relation):
        r"""Sets the comb_relation of this ShowResourceGroupResponse.

        **参数解释**： 组合匹配参数。已废弃。 

        :param comb_relation: The comb_relation of this ShowResourceGroupResponse.
        :type comb_relation: object
        """
        self._comb_relation = comb_relation

    @property
    def notification_enabled(self):
        r"""Gets the notification_enabled of this ShowResourceGroupResponse.

        **参数解释**： 是否开启告警通知。已废弃。 

        :return: The notification_enabled of this ShowResourceGroupResponse.
        :rtype: bool
        """
        return self._notification_enabled

    @notification_enabled.setter
    def notification_enabled(self, notification_enabled):
        r"""Sets the notification_enabled of this ShowResourceGroupResponse.

        **参数解释**： 是否开启告警通知。已废弃。 

        :param notification_enabled: The notification_enabled of this ShowResourceGroupResponse.
        :type notification_enabled: bool
        """
        self._notification_enabled = notification_enabled

    @property
    def notification_manner(self):
        r"""Gets the notification_manner of this ShowResourceGroupResponse.

        **参数解释**： 通知方式。已废弃。 

        :return: The notification_manner of this ShowResourceGroupResponse.
        :rtype: str
        """
        return self._notification_manner

    @notification_manner.setter
    def notification_manner(self, notification_manner):
        r"""Sets the notification_manner of this ShowResourceGroupResponse.

        **参数解释**： 通知方式。已废弃。 

        :param notification_manner: The notification_manner of this ShowResourceGroupResponse.
        :type notification_manner: str
        """
        self._notification_manner = notification_manner

    def to_dict(self):
        import warnings
        warnings.warn("ShowResourceGroupResponse.to_dict() is deprecated and no longer maintained, "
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
        if not isinstance(other, ShowResourceGroupResponse):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
