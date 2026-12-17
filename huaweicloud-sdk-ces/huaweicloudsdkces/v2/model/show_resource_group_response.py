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
        'create_time': 'datetime',
        'update_time': 'datetime',
        'enterprise_project_id': 'str',
        'type': 'str',
        'association_ep_ids': 'list[str]',
        'tags': 'list[ResourceGroupTagRelationResp]',
        'instances': 'list[InstanceResp]',
        'comb_relation': 'CombRelationResp',
        'related_ep_ids': 'list[str]',
        'enterprise_project_id_and_tags': 'list[EnterpriseProjectIdAndTags]',
        'status': 'str',
        'event_status': 'str',
        'resource_statistics': 'GetResourceGroupRespResourceStatistics',
        'resource_level': 'str',
        'product_names': 'str',
        'ep_resource_statistics': 'list[EpResourceStatistics]',
        'association_alarm_templates': 'list[AssociationAlarmTemplate]'
    }

    attribute_map = {
        'group_name': 'group_name',
        'group_id': 'group_id',
        'create_time': 'create_time',
        'update_time': 'update_time',
        'enterprise_project_id': 'enterprise_project_id',
        'type': 'type',
        'association_ep_ids': 'association_ep_ids',
        'tags': 'tags',
        'instances': 'instances',
        'comb_relation': 'comb_relation',
        'related_ep_ids': 'related_ep_ids',
        'enterprise_project_id_and_tags': 'enterprise_project_id_and_tags',
        'status': 'status',
        'event_status': 'event_status',
        'resource_statistics': 'resource_statistics',
        'resource_level': 'resource_level',
        'product_names': 'product_names',
        'ep_resource_statistics': 'ep_resource_statistics',
        'association_alarm_templates': 'association_alarm_templates'
    }

    def __init__(self, group_name=None, group_id=None, create_time=None, update_time=None, enterprise_project_id=None, type=None, association_ep_ids=None, tags=None, instances=None, comb_relation=None, related_ep_ids=None, enterprise_project_id_and_tags=None, status=None, event_status=None, resource_statistics=None, resource_level=None, product_names=None, ep_resource_statistics=None, association_alarm_templates=None):
        r"""ShowResourceGroupResponse

        The model defined in huaweicloud sdk

        :param group_name: **参数解释**： 资源分组的名称。 **取值范围**： 只能为字母、数字、汉字、-或_，长度为1到128个字符。 
        :type group_name: str
        :param group_id: **参数解释**： 资源分组ID。 **取值范围**： 以rg开头，后跟22位由字母或数字组成的字符串。长度为2到24个字符。 
        :type group_id: str
        :param create_time: **参数解释**： 资源分组的创建时间。 **取值范围**： 不涉及。 
        :type create_time: datetime
        :param update_time: **参数解释**： 资源分组的修改时间 **取值范围**： 不涉及。 
        :type update_time: datetime
        :param enterprise_project_id: **参数解释**： 资源分组归属企业项目ID。 **取值范围**： 由数字、字母和-组成，或者为0（默认企业项目ID）。 
        :type enterprise_project_id: str
        :param type: **参数解释**： 资源添加/匹配方式。 **取值范围**： - EPS：匹配企业项目 - TAG：匹配标签 - NAME：匹配实例名称 - COMB：组合匹配 - Manual：手动添加 
        :type type: str
        :param association_ep_ids: **参数解释**： 该资源分组内包含的资源来源的企业项目ID，type为EPS时必传 
        :type association_ep_ids: list[str]
        :param tags: **参数解释**： 当资源匹配规则为匹配标签时，所指定的标签规则 
        :type tags: list[:class:`huaweicloudsdkces.v2.ResourceGroupTagRelationResp`]
        :param instances: **参数解释**： 实例名称匹配参数。 
        :type instances: list[:class:`huaweicloudsdkces.v2.InstanceResp`]
        :param comb_relation: 
        :type comb_relation: :class:`huaweicloudsdkces.v2.CombRelationResp`
        :param related_ep_ids: **参数解释**： 当资源匹配规则为匹配企业项目时，指定的企业项目列表。 
        :type related_ep_ids: list[str]
        :param enterprise_project_id_and_tags: **参数解释**： 匹配企业项目或匹配标签参数。 
        :type enterprise_project_id_and_tags: list[:class:`huaweicloudsdkces.v2.EnterpriseProjectIdAndTags`]
        :param status: **参数解释**： 资源分组关联的指标类型告警规则的告警状态。 **取值范围**： - health: 表示资源分组关联的指标类型告警规则未触发告警。 - unhealthy: 表示资源分组关联的指标类型告警规则已触发告警。 - no_alarm_rule: 表示资源分组未关联指标类型告警规则。 
        :type status: str
        :param event_status: **参数解释**： 资源分组关联的事件类型告警规则的告警状态。 **取值范围**： - health: 表示资源分组关联的事件类型告警规则未触发告警。 - unhealthy: 表示资源分组关联的事件类型告警规则已触发告警。 - no_alarm_rule: 表示资源分组未关联事件类型告警规则。 
        :type event_status: str
        :param resource_statistics: 
        :type resource_statistics: :class:`huaweicloudsdkces.v2.GetResourceGroupRespResourceStatistics`
        :param resource_level: **参数解释**： 资源等级。 **取值范围**： - product: 云产品 - dimension: 子维度 
        :type resource_level: str
        :param product_names: **参数解释**： 创建资源层级为云产品时的云产品名称，一般由“服务命名空间,服务首层维度名称”组成，如“SYS.ECS,instance_id”。多个云产品则用“;”隔开，如“SERVICE.BMS,instance_id;SYS.ECS,instance_id”。 **取值范围**： 长度0到10240个字符。 
        :type product_names: str
        :param ep_resource_statistics: **参数解释**： 每个企业项目关联的资源状态。 
        :type ep_resource_statistics: list[:class:`huaweicloudsdkces.v2.EpResourceStatistics`]
        :param association_alarm_templates: **参数解释**： 关联的告警模板列表。 
        :type association_alarm_templates: list[:class:`huaweicloudsdkces.v2.AssociationAlarmTemplate`]
        """
        
        super().__init__()

        self._group_name = None
        self._group_id = None
        self._create_time = None
        self._update_time = None
        self._enterprise_project_id = None
        self._type = None
        self._association_ep_ids = None
        self._tags = None
        self._instances = None
        self._comb_relation = None
        self._related_ep_ids = None
        self._enterprise_project_id_and_tags = None
        self._status = None
        self._event_status = None
        self._resource_statistics = None
        self._resource_level = None
        self._product_names = None
        self._ep_resource_statistics = None
        self._association_alarm_templates = None
        self.discriminator = None

        if group_name is not None:
            self.group_name = group_name
        if group_id is not None:
            self.group_id = group_id
        if create_time is not None:
            self.create_time = create_time
        if update_time is not None:
            self.update_time = update_time
        if enterprise_project_id is not None:
            self.enterprise_project_id = enterprise_project_id
        if type is not None:
            self.type = type
        if association_ep_ids is not None:
            self.association_ep_ids = association_ep_ids
        if tags is not None:
            self.tags = tags
        if instances is not None:
            self.instances = instances
        if comb_relation is not None:
            self.comb_relation = comb_relation
        if related_ep_ids is not None:
            self.related_ep_ids = related_ep_ids
        if enterprise_project_id_and_tags is not None:
            self.enterprise_project_id_and_tags = enterprise_project_id_and_tags
        if status is not None:
            self.status = status
        if event_status is not None:
            self.event_status = event_status
        if resource_statistics is not None:
            self.resource_statistics = resource_statistics
        if resource_level is not None:
            self.resource_level = resource_level
        if product_names is not None:
            self.product_names = product_names
        if ep_resource_statistics is not None:
            self.ep_resource_statistics = ep_resource_statistics
        if association_alarm_templates is not None:
            self.association_alarm_templates = association_alarm_templates

    @property
    def group_name(self):
        r"""Gets the group_name of this ShowResourceGroupResponse.

        **参数解释**： 资源分组的名称。 **取值范围**： 只能为字母、数字、汉字、-或_，长度为1到128个字符。 

        :return: The group_name of this ShowResourceGroupResponse.
        :rtype: str
        """
        return self._group_name

    @group_name.setter
    def group_name(self, group_name):
        r"""Sets the group_name of this ShowResourceGroupResponse.

        **参数解释**： 资源分组的名称。 **取值范围**： 只能为字母、数字、汉字、-或_，长度为1到128个字符。 

        :param group_name: The group_name of this ShowResourceGroupResponse.
        :type group_name: str
        """
        self._group_name = group_name

    @property
    def group_id(self):
        r"""Gets the group_id of this ShowResourceGroupResponse.

        **参数解释**： 资源分组ID。 **取值范围**： 以rg开头，后跟22位由字母或数字组成的字符串。长度为2到24个字符。 

        :return: The group_id of this ShowResourceGroupResponse.
        :rtype: str
        """
        return self._group_id

    @group_id.setter
    def group_id(self, group_id):
        r"""Sets the group_id of this ShowResourceGroupResponse.

        **参数解释**： 资源分组ID。 **取值范围**： 以rg开头，后跟22位由字母或数字组成的字符串。长度为2到24个字符。 

        :param group_id: The group_id of this ShowResourceGroupResponse.
        :type group_id: str
        """
        self._group_id = group_id

    @property
    def create_time(self):
        r"""Gets the create_time of this ShowResourceGroupResponse.

        **参数解释**： 资源分组的创建时间。 **取值范围**： 不涉及。 

        :return: The create_time of this ShowResourceGroupResponse.
        :rtype: datetime
        """
        return self._create_time

    @create_time.setter
    def create_time(self, create_time):
        r"""Sets the create_time of this ShowResourceGroupResponse.

        **参数解释**： 资源分组的创建时间。 **取值范围**： 不涉及。 

        :param create_time: The create_time of this ShowResourceGroupResponse.
        :type create_time: datetime
        """
        self._create_time = create_time

    @property
    def update_time(self):
        r"""Gets the update_time of this ShowResourceGroupResponse.

        **参数解释**： 资源分组的修改时间 **取值范围**： 不涉及。 

        :return: The update_time of this ShowResourceGroupResponse.
        :rtype: datetime
        """
        return self._update_time

    @update_time.setter
    def update_time(self, update_time):
        r"""Sets the update_time of this ShowResourceGroupResponse.

        **参数解释**： 资源分组的修改时间 **取值范围**： 不涉及。 

        :param update_time: The update_time of this ShowResourceGroupResponse.
        :type update_time: datetime
        """
        self._update_time = update_time

    @property
    def enterprise_project_id(self):
        r"""Gets the enterprise_project_id of this ShowResourceGroupResponse.

        **参数解释**： 资源分组归属企业项目ID。 **取值范围**： 由数字、字母和-组成，或者为0（默认企业项目ID）。 

        :return: The enterprise_project_id of this ShowResourceGroupResponse.
        :rtype: str
        """
        return self._enterprise_project_id

    @enterprise_project_id.setter
    def enterprise_project_id(self, enterprise_project_id):
        r"""Sets the enterprise_project_id of this ShowResourceGroupResponse.

        **参数解释**： 资源分组归属企业项目ID。 **取值范围**： 由数字、字母和-组成，或者为0（默认企业项目ID）。 

        :param enterprise_project_id: The enterprise_project_id of this ShowResourceGroupResponse.
        :type enterprise_project_id: str
        """
        self._enterprise_project_id = enterprise_project_id

    @property
    def type(self):
        r"""Gets the type of this ShowResourceGroupResponse.

        **参数解释**： 资源添加/匹配方式。 **取值范围**： - EPS：匹配企业项目 - TAG：匹配标签 - NAME：匹配实例名称 - COMB：组合匹配 - Manual：手动添加 

        :return: The type of this ShowResourceGroupResponse.
        :rtype: str
        """
        return self._type

    @type.setter
    def type(self, type):
        r"""Sets the type of this ShowResourceGroupResponse.

        **参数解释**： 资源添加/匹配方式。 **取值范围**： - EPS：匹配企业项目 - TAG：匹配标签 - NAME：匹配实例名称 - COMB：组合匹配 - Manual：手动添加 

        :param type: The type of this ShowResourceGroupResponse.
        :type type: str
        """
        self._type = type

    @property
    def association_ep_ids(self):
        r"""Gets the association_ep_ids of this ShowResourceGroupResponse.

        **参数解释**： 该资源分组内包含的资源来源的企业项目ID，type为EPS时必传 

        :return: The association_ep_ids of this ShowResourceGroupResponse.
        :rtype: list[str]
        """
        return self._association_ep_ids

    @association_ep_ids.setter
    def association_ep_ids(self, association_ep_ids):
        r"""Sets the association_ep_ids of this ShowResourceGroupResponse.

        **参数解释**： 该资源分组内包含的资源来源的企业项目ID，type为EPS时必传 

        :param association_ep_ids: The association_ep_ids of this ShowResourceGroupResponse.
        :type association_ep_ids: list[str]
        """
        self._association_ep_ids = association_ep_ids

    @property
    def tags(self):
        r"""Gets the tags of this ShowResourceGroupResponse.

        **参数解释**： 当资源匹配规则为匹配标签时，所指定的标签规则 

        :return: The tags of this ShowResourceGroupResponse.
        :rtype: list[:class:`huaweicloudsdkces.v2.ResourceGroupTagRelationResp`]
        """
        return self._tags

    @tags.setter
    def tags(self, tags):
        r"""Sets the tags of this ShowResourceGroupResponse.

        **参数解释**： 当资源匹配规则为匹配标签时，所指定的标签规则 

        :param tags: The tags of this ShowResourceGroupResponse.
        :type tags: list[:class:`huaweicloudsdkces.v2.ResourceGroupTagRelationResp`]
        """
        self._tags = tags

    @property
    def instances(self):
        r"""Gets the instances of this ShowResourceGroupResponse.

        **参数解释**： 实例名称匹配参数。 

        :return: The instances of this ShowResourceGroupResponse.
        :rtype: list[:class:`huaweicloudsdkces.v2.InstanceResp`]
        """
        return self._instances

    @instances.setter
    def instances(self, instances):
        r"""Sets the instances of this ShowResourceGroupResponse.

        **参数解释**： 实例名称匹配参数。 

        :param instances: The instances of this ShowResourceGroupResponse.
        :type instances: list[:class:`huaweicloudsdkces.v2.InstanceResp`]
        """
        self._instances = instances

    @property
    def comb_relation(self):
        r"""Gets the comb_relation of this ShowResourceGroupResponse.

        :return: The comb_relation of this ShowResourceGroupResponse.
        :rtype: :class:`huaweicloudsdkces.v2.CombRelationResp`
        """
        return self._comb_relation

    @comb_relation.setter
    def comb_relation(self, comb_relation):
        r"""Sets the comb_relation of this ShowResourceGroupResponse.

        :param comb_relation: The comb_relation of this ShowResourceGroupResponse.
        :type comb_relation: :class:`huaweicloudsdkces.v2.CombRelationResp`
        """
        self._comb_relation = comb_relation

    @property
    def related_ep_ids(self):
        r"""Gets the related_ep_ids of this ShowResourceGroupResponse.

        **参数解释**： 当资源匹配规则为匹配企业项目时，指定的企业项目列表。 

        :return: The related_ep_ids of this ShowResourceGroupResponse.
        :rtype: list[str]
        """
        return self._related_ep_ids

    @related_ep_ids.setter
    def related_ep_ids(self, related_ep_ids):
        r"""Sets the related_ep_ids of this ShowResourceGroupResponse.

        **参数解释**： 当资源匹配规则为匹配企业项目时，指定的企业项目列表。 

        :param related_ep_ids: The related_ep_ids of this ShowResourceGroupResponse.
        :type related_ep_ids: list[str]
        """
        self._related_ep_ids = related_ep_ids

    @property
    def enterprise_project_id_and_tags(self):
        r"""Gets the enterprise_project_id_and_tags of this ShowResourceGroupResponse.

        **参数解释**： 匹配企业项目或匹配标签参数。 

        :return: The enterprise_project_id_and_tags of this ShowResourceGroupResponse.
        :rtype: list[:class:`huaweicloudsdkces.v2.EnterpriseProjectIdAndTags`]
        """
        return self._enterprise_project_id_and_tags

    @enterprise_project_id_and_tags.setter
    def enterprise_project_id_and_tags(self, enterprise_project_id_and_tags):
        r"""Sets the enterprise_project_id_and_tags of this ShowResourceGroupResponse.

        **参数解释**： 匹配企业项目或匹配标签参数。 

        :param enterprise_project_id_and_tags: The enterprise_project_id_and_tags of this ShowResourceGroupResponse.
        :type enterprise_project_id_and_tags: list[:class:`huaweicloudsdkces.v2.EnterpriseProjectIdAndTags`]
        """
        self._enterprise_project_id_and_tags = enterprise_project_id_and_tags

    @property
    def status(self):
        r"""Gets the status of this ShowResourceGroupResponse.

        **参数解释**： 资源分组关联的指标类型告警规则的告警状态。 **取值范围**： - health: 表示资源分组关联的指标类型告警规则未触发告警。 - unhealthy: 表示资源分组关联的指标类型告警规则已触发告警。 - no_alarm_rule: 表示资源分组未关联指标类型告警规则。 

        :return: The status of this ShowResourceGroupResponse.
        :rtype: str
        """
        return self._status

    @status.setter
    def status(self, status):
        r"""Sets the status of this ShowResourceGroupResponse.

        **参数解释**： 资源分组关联的指标类型告警规则的告警状态。 **取值范围**： - health: 表示资源分组关联的指标类型告警规则未触发告警。 - unhealthy: 表示资源分组关联的指标类型告警规则已触发告警。 - no_alarm_rule: 表示资源分组未关联指标类型告警规则。 

        :param status: The status of this ShowResourceGroupResponse.
        :type status: str
        """
        self._status = status

    @property
    def event_status(self):
        r"""Gets the event_status of this ShowResourceGroupResponse.

        **参数解释**： 资源分组关联的事件类型告警规则的告警状态。 **取值范围**： - health: 表示资源分组关联的事件类型告警规则未触发告警。 - unhealthy: 表示资源分组关联的事件类型告警规则已触发告警。 - no_alarm_rule: 表示资源分组未关联事件类型告警规则。 

        :return: The event_status of this ShowResourceGroupResponse.
        :rtype: str
        """
        return self._event_status

    @event_status.setter
    def event_status(self, event_status):
        r"""Sets the event_status of this ShowResourceGroupResponse.

        **参数解释**： 资源分组关联的事件类型告警规则的告警状态。 **取值范围**： - health: 表示资源分组关联的事件类型告警规则未触发告警。 - unhealthy: 表示资源分组关联的事件类型告警规则已触发告警。 - no_alarm_rule: 表示资源分组未关联事件类型告警规则。 

        :param event_status: The event_status of this ShowResourceGroupResponse.
        :type event_status: str
        """
        self._event_status = event_status

    @property
    def resource_statistics(self):
        r"""Gets the resource_statistics of this ShowResourceGroupResponse.

        :return: The resource_statistics of this ShowResourceGroupResponse.
        :rtype: :class:`huaweicloudsdkces.v2.GetResourceGroupRespResourceStatistics`
        """
        return self._resource_statistics

    @resource_statistics.setter
    def resource_statistics(self, resource_statistics):
        r"""Sets the resource_statistics of this ShowResourceGroupResponse.

        :param resource_statistics: The resource_statistics of this ShowResourceGroupResponse.
        :type resource_statistics: :class:`huaweicloudsdkces.v2.GetResourceGroupRespResourceStatistics`
        """
        self._resource_statistics = resource_statistics

    @property
    def resource_level(self):
        r"""Gets the resource_level of this ShowResourceGroupResponse.

        **参数解释**： 资源等级。 **取值范围**： - product: 云产品 - dimension: 子维度 

        :return: The resource_level of this ShowResourceGroupResponse.
        :rtype: str
        """
        return self._resource_level

    @resource_level.setter
    def resource_level(self, resource_level):
        r"""Sets the resource_level of this ShowResourceGroupResponse.

        **参数解释**： 资源等级。 **取值范围**： - product: 云产品 - dimension: 子维度 

        :param resource_level: The resource_level of this ShowResourceGroupResponse.
        :type resource_level: str
        """
        self._resource_level = resource_level

    @property
    def product_names(self):
        r"""Gets the product_names of this ShowResourceGroupResponse.

        **参数解释**： 创建资源层级为云产品时的云产品名称，一般由“服务命名空间,服务首层维度名称”组成，如“SYS.ECS,instance_id”。多个云产品则用“;”隔开，如“SERVICE.BMS,instance_id;SYS.ECS,instance_id”。 **取值范围**： 长度0到10240个字符。 

        :return: The product_names of this ShowResourceGroupResponse.
        :rtype: str
        """
        return self._product_names

    @product_names.setter
    def product_names(self, product_names):
        r"""Sets the product_names of this ShowResourceGroupResponse.

        **参数解释**： 创建资源层级为云产品时的云产品名称，一般由“服务命名空间,服务首层维度名称”组成，如“SYS.ECS,instance_id”。多个云产品则用“;”隔开，如“SERVICE.BMS,instance_id;SYS.ECS,instance_id”。 **取值范围**： 长度0到10240个字符。 

        :param product_names: The product_names of this ShowResourceGroupResponse.
        :type product_names: str
        """
        self._product_names = product_names

    @property
    def ep_resource_statistics(self):
        r"""Gets the ep_resource_statistics of this ShowResourceGroupResponse.

        **参数解释**： 每个企业项目关联的资源状态。 

        :return: The ep_resource_statistics of this ShowResourceGroupResponse.
        :rtype: list[:class:`huaweicloudsdkces.v2.EpResourceStatistics`]
        """
        return self._ep_resource_statistics

    @ep_resource_statistics.setter
    def ep_resource_statistics(self, ep_resource_statistics):
        r"""Sets the ep_resource_statistics of this ShowResourceGroupResponse.

        **参数解释**： 每个企业项目关联的资源状态。 

        :param ep_resource_statistics: The ep_resource_statistics of this ShowResourceGroupResponse.
        :type ep_resource_statistics: list[:class:`huaweicloudsdkces.v2.EpResourceStatistics`]
        """
        self._ep_resource_statistics = ep_resource_statistics

    @property
    def association_alarm_templates(self):
        r"""Gets the association_alarm_templates of this ShowResourceGroupResponse.

        **参数解释**： 关联的告警模板列表。 

        :return: The association_alarm_templates of this ShowResourceGroupResponse.
        :rtype: list[:class:`huaweicloudsdkces.v2.AssociationAlarmTemplate`]
        """
        return self._association_alarm_templates

    @association_alarm_templates.setter
    def association_alarm_templates(self, association_alarm_templates):
        r"""Sets the association_alarm_templates of this ShowResourceGroupResponse.

        **参数解释**： 关联的告警模板列表。 

        :param association_alarm_templates: The association_alarm_templates of this ShowResourceGroupResponse.
        :type association_alarm_templates: list[:class:`huaweicloudsdkces.v2.AssociationAlarmTemplate`]
        """
        self._association_alarm_templates = association_alarm_templates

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
